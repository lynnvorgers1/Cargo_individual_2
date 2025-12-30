import pandas as pd
import gurobipy as gp
from gurobipy import GRB
import matplotlib.pyplot as plt

def analyze_constraints(model, F, K, S):
    print("===== Constraint Analysis =====\n")
    
    # 1. Capacity constraints
    print("Capacity Constraints:")
    for f in F:
        constr_w = model.getConstrByName(f"weight_cap_{f}")
        constr_v = model.getConstrByName(f"volume_cap_{f}")
        if constr_w.Slack == 0:
            print(f"  {f}: Weight capacity binding")
        else:
            print(f"  {f}: Weight capacity slack = {constr_w.Slack}")
        if constr_v.Slack == 0:
            print(f"  {f}: Volume capacity binding")
        else:
            print(f"  {f}: Volume capacity slack = {constr_v.Slack}")
    print("\n")

    # 2. Plan limit constraints (y <= x)
    print("Plan Limit Constraints (y <= x):")
    for f in F:
        for k in K:
            for s in S:
                constr_name = f"plan_limit_{f}_{k}_{s}"
                constr = model.getConstrByName(constr_name)
                if constr.Slack == 0:
                    print(f"  Binding: {constr_name}")
    print("\n")

    # 3. Demand constraints (sum y + z = demand)
    print("Demand Constraints:")
    for k in K:
        for s in S:
            constr_name = f"demand_{k}_{s}"
            constr = model.getConstrByName(constr_name)
            if constr.Slack == 0:
                print(f"  {constr_name}: fully satisfied")
            else:
                print(f"  {constr_name}: unmet demand, slack = {constr.Slack}")
    print("\n")


# Freighters data
Freighter = pd.DataFrame({
    'c_f_w': [20000, 30000],   # weight capacity
    'c_f_v': [100, 150],    # volume capacity
}, index=['freighter_1', 'freighter_2'])


# Commodity types data
Commodities = pd.DataFrame({
    'w_k': [10, 8, 5],   # weight per unit
    'v_k': [0.08, 0.06, 0.03],   # volume per unit
    'c_k': [2, 2, 2],      # cost per unit
    'r_k': [10, 10, 10],    # revenue per unit
    'n_k': [8, 8, 8],      # penalty per unit
}, index=['electronics', 'fresh', 'express'])

# Scenarios data
Scenarios = pd.DataFrame({
    'p_s': [0.2, 0.5, 0.3],
    'electronics': [800, 1200, 1500],  
    'fresh': [500, 700, 1000],   
    'express': [300, 500, 700],  
}, index=['low', 'medium', 'high'])


"""
After doing so, you realize that you made a mistake, as some of the cost-related parameters in Table 3
are actually commodity- or flight-dependent. In particular, Ck becomes Ckf , with the value being
1.8 if f = 1 and 2.2 if f = 2 (the second flight is operated with a larger, yet more expensive aircraft.
Formally, it is just a Cf , as the cost is still commodity-independent, but let us leave it as Ckf for the sake
of generalizability). As for the commodities, the updated values for Rk and Nk are, respectively, 10, 8, and
12 and 4, 8, and 12 for electronics, fresh, and express (note that they are still flight-independent). Compute
the new optimal solution and discuss which changes can be seen in the demand allocation and, again, try to
provide some managerial insights.
The deliverables of this assignment are 2, namely:
"""
sensitivity = True
if sensitivity is True:
    # Update cost-related parameters
    Commodities.loc['electronics', 'r_k'] = 10
    Commodities.loc['fresh', 'r_k'] = 8
    Commodities.loc['express', 'r_k'] = 12

    Commodities.loc['electronics', 'n_k'] = 4
    Commodities.loc['fresh', 'n_k'] = 8
    Commodities.loc['express', 'n_k'] = 12

    c_kf = pd.DataFrame(
    {
        'freighter_1': [1.8, 1.8, 1.8],
        'freighter_2': [2.2, 2.2, 2.2],
    },
    index=['electronics', 'fresh', 'express'])

    # Scenarios.loc['extreme'] = [0.1, 4000, 3000, 2000]


# Sets
F = Freighter.index.tolist()        # flights / freighters
K = Commodities.index.tolist()      # commodities
S = Scenarios.index.tolist()        # scenarios

# Initialize model
model = gp.Model("Two_Stage_Stochastic")

# Variables
x = model.addVars(F, K, vtype=GRB.INTEGER, name="x")
y = model.addVars(F,K,S, vtype=GRB.INTEGER, name="y")
z = model.addVars(K,S, vtype=GRB.INTEGER, name="z")

# Objective: Maximize expected profit
# Sum over reservation cost, minus (per scenario): revenue per transport, transportation cost and penalty for untransported goods
if sensitivity is True:
    expected_profit = - gp.quicksum(c_kf.loc[k, f] * x[f, k] for f in F for k in K) \
        + gp.quicksum(
            Scenarios.loc[s, 'p_s'] * (
                gp.quicksum(Commodities.loc[k, 'r_k'] * y[f, k, s] for f in F for k in K)
                - gp.quicksum(Commodities.loc[k, 'n_k'] * z[k, s] for k in K)
            )
            for s in S)
else:
    expected_profit = - gp.quicksum(Commodities.loc[k, 'c_k'] * x[f, k] for f in F for k in K) \
        + gp.quicksum(
            Scenarios.loc[s, 'p_s'] * (
                gp.quicksum(Commodities.loc[k, 'r_k'] * y[f, k, s] for f in F for k in K)
                - gp.quicksum(Commodities.loc[k, 'n_k'] * z[k, s] for k in K)
            )
            for s in S)
    
model.setObjective(expected_profit, GRB.MAXIMIZE)

# Constraints
# Capacity constraints (first stage)
for f in F:
    model.addConstr(
        gp.quicksum(Commodities.loc[k, 'w_k'] * x[f, k] for k in K) <= Freighter.loc[f, 'c_f_w'],
        name=f"weight_cap_{f}"
    )
    model.addConstr(
        gp.quicksum(Commodities.loc[k, 'v_k'] * x[f, k] for k in K) <= Freighter.loc[f, 'c_f_v'],
        name=f"volume_cap_{f}"
    )

# Transport limited by plan
for f in F:
    for k in K:
        for s in S:
            model.addConstr(
                y[f, k, s] <= x[f, k],
                name=f"plan_limit_{f}_{k}_{s}"
            )

# Demand balance
for k in K:
    for s in S:
        model.addConstr(
            gp.quicksum(y[f, k, s] for f in F) + z[k, s] == Scenarios.loc[s, k],
            name=f"demand_{k}_{s}"
        )

model.optimize()
# Print results
if model.status == GRB.OPTIMAL:
    model.write("Two_Stage_Stochastic.lp")
    print(f"Optimal Expected Profit: {model.objVal}")
    print("First Stage Decisions (x):")
    for f in F:
        for k in K:
            if x[f, k].x > 0:
                print(f"  Freighter {f}, Commodity {k}: {x[f, k].x}")
    print("Second Stage Decisions (y and z):")
    for s in S:
        print(f"Scenario {s}:")
        for f in F:
            for k in K:
                if y[f, k, s].x > 0:
                    print(f"  Transported on Freighter {f}, Commodity {k}: {y[f, k, s].x}")
        for k in K:
            if z[k, s].x > 0:
                print(f"  Not Transported Commodity {k}: {z[k, s].x}")

    # Usage:
    analyze_constraints(model, F, K, S)

# All decision variables in an excel file
df_x = pd.DataFrame([(f, k, x[f, k].x) for f in F for k in K], columns=['Freighter', 'Commodity', 'x'])
df_y = pd.DataFrame([(f, k, s, y[f, k, s].x) for f in F for k in K for s in S], columns=['Freighter', 'Commodity', 'Scenario', 'y'])
df_z = pd.DataFrame([(k, s, z[k, s].x) for k in K for s in S], columns=['Commodity', 'Scenario', 'z'])  
if sensitivity is True:
    df_c_kf = pd.DataFrame(
        [(k, f, c_kf.loc[k, f]) for k in K for f in F],
        columns=['Commodity', 'Freighter', 'Cost']
    )
    with pd.ExcelWriter('decision_variables_changed.xlsx') as writer:
        df_x.to_excel(writer, sheet_name='First_Stage_x', index=False)
        df_y.to_excel(writer, sheet_name='Second_Stage_y', index=False)
        df_z.to_excel(writer, sheet_name='Second_Stage_z', index=False)     
        df_c_kf.to_excel(writer, sheet_name='Cost_Ckf', index=False)

else:
    with pd.ExcelWriter('decision_variables.xlsx') as writer:
        df_x.to_excel(writer, sheet_name='First_Stage_x', index=False)
        df_y.to_excel(writer, sheet_name='Second_Stage_y', index=False)
        df_z.to_excel(writer, sheet_name='Second_Stage_z', index=False)     

