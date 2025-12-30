# import pandas as pd
# import matplotlib.pyplot as plt

# file_initial = "decision_variables.xlsx"
# file_adapted = "decision_variables_changed.xlsx"

# # Load x tables
# x_init = pd.read_excel(file_initial, sheet_name="First_Stage_x", index_col=0)
# x_adapt = pd.read_excel(file_adapted, sheet_name="First_Stage_x", index_col=0)

# y_init = pd.read_excel(file_initial, sheet_name="Second_Stage_y", index_col=0)
# y_adapt = pd.read_excel(file_adapted, sheet_name="Second_Stage_y", index_col=0)

# freighters = {"freighter_1", "freighter_2"}
# commodities = {"electronics", "fresh", "express"}

# for freighter in freighters:
#     for commodity in commodities:
#         # Use .loc with index + column
#         x_val_init = x_init.loc[freighter].loc[x_init.loc[freighter, "Commodity"] == commodity, "x"].values[0]
#         x_val_adapt = x_adapt.loc[freighter].loc[x_adapt.loc[freighter, "Commodity"] == commodity, "x"].values[0]

#         y_val_init = y_init.loc[freighter].loc[(y_init.loc[freighter, "Commodity"] == commodity), "y"].values[0]
#         y_val_adapt = y_adapt.loc[freighter].loc[(y_adapt.loc[freighter, "Commodity"] == commodity), "y"].values[0]

#         # Make lists to plot 

# plt.figure(figsize=(10, 5))
# plt.bar(['Initial', 'Adapted'], [x_val_init, x_val_adapt], color=['blue', 'orange'])
# plt.title(f'First Stage Decision x for {freighter} - {commodity}')
# plt.ylabel('x value')
# plt.savefig(f'x_{freighter}_{commodity}.png')
# plt.close()

# plt.figure(figsize=(10, 5))
# plt.bar(['Initial', 'Adapted'], [y_val_init, y_val_adapt], color=['blue', 'orange'])
# plt.title(f'Second Stage Decision y for {freighter} - {commodity}')
# plt.ylabel('y value')
# plt.savefig(f'y_{freighter}_{commodity}.png')   
# plt.close()
        

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_initial = "decision_variables.xlsx"
file_adapted = "decision_variables_changed.xlsx"

# Load data (NO index_col)
x_init = pd.read_excel(file_initial, sheet_name="First_Stage_x")
x_adapt = pd.read_excel(file_adapted, sheet_name="First_Stage_x")

y_init = pd.read_excel(file_initial, sheet_name="Second_Stage_y")
y_adapt = pd.read_excel(file_adapted, sheet_name="Second_Stage_y")

def plot_x(df_init, df_adapt, freighter, title):
    commodities = df_init["Commodity"].unique()

    init_vals = []
    adapt_vals = []

    for c in commodities:
        init_vals.append(
            df_init[(df_init["Freighter"] == freighter) &
                    (df_init["Commodity"] == c)]["x"].values[0]
        )
        adapt_vals.append(
            df_adapt[(df_adapt["Freighter"] == freighter) &
                     (df_adapt["Commodity"] == c)]["x"].values[0]
        )

    x = np.arange(len(commodities))
    width = 0.35

    plt.figure(figsize=(10,6))  # slightly bigger for reports
    plt.bar(x - width/2, init_vals, width, label="Initial")
    plt.bar(x + width/2, adapt_vals, width, label="Adapted")

    plt.xticks(x, commodities, fontsize=14)       # bigger tick labels
    plt.yticks(fontsize=14)                       # bigger y-axis numbers
    plt.ylabel("x", fontsize=16)                  # bigger y-label
    plt.title(title, fontsize=18)                 # bigger title
    plt.legend(fontsize=14)                       # bigger legend
    plt.tight_layout()
    plt.show()


def plot_y(df_init, df_adapt, freighter, title):
    scenarios = df_init["Scenario"].unique()
    commodities = df_init["Commodity"].unique()

    x_pos = []
    init_vals = []
    adapt_vals = []
    labels = []

    pos = 0
    for s in scenarios:
        for c in commodities:
            init_vals.append(
                df_init[(df_init["Freighter"] == freighter) &
                        (df_init["Scenario"] == s) &
                        (df_init["Commodity"] == c)]["y"].values[0]
            )
            adapt_vals.append(
                df_adapt[(df_adapt["Freighter"] == freighter) &
                         (df_adapt["Scenario"] == s) &
                         (df_adapt["Commodity"] == c)]["y"].values[0]
            )

            x_pos.append(pos)
            labels.append(f"{c}\n{s}")
            pos += 1
        pos += 1  # space between scenarios

    x_pos = np.array(x_pos)
    width = 0.35

    plt.figure(figsize=(12,6))
    plt.bar(x_pos - width/2, init_vals, width, label="Initial")
    plt.bar(x_pos + width/2, adapt_vals, width, label="Adapted")

    plt.xticks(x_pos, labels, rotation=45, ha="right")
    plt.ylabel("y")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_decision(df_init, df_adapt, value_col, freighter, title):
    scenarios = df_init["Scenario"].unique()
    commodities = df_init["Commodity"].unique()

    bar_width = 0.35
    x_pos = []
    init_vals = []
    adapt_vals = []
    labels = []

    pos = 0
    for s in scenarios:
        for c in commodities:
            init_val = df_init[
                (df_init["Freighter"] == freighter) &
                (df_init["Scenario"] == s) &
                (df_init["Commodity"] == c)
            ][value_col].values[0]

            adapt_val = df_adapt[
                (df_adapt["Freighter"] == freighter) &
                (df_adapt["Scenario"] == s) &
                (df_adapt["Commodity"] == c)
            ][value_col].values[0]

            x_pos.append(pos)
            init_vals.append(init_val)
            adapt_vals.append(adapt_val)
            labels.append(f"{c}\n{s}")
            pos += 1

        pos += 1  # space between scenarios

    x_pos = np.array(x_pos)

    plt.figure(figsize=(12, 6))
    plt.bar(x_pos - bar_width/2, init_vals, bar_width, label="Initial")
    plt.bar(x_pos + bar_width/2, adapt_vals, bar_width, label="Adapted")

    plt.xticks(x_pos, labels, rotation=45, ha="right")
    plt.ylabel(value_col)
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()


# =========================
# 4 required plots
# =========================
plot_x(x_init, x_adapt, "freighter_1", "Reserved units per commodity (x) on Freighter 1")
plot_x(x_init, x_adapt, "freighter_2", "Reserved units per commodity (x) on Freighter 2")

plot_y(y_init, y_adapt, "freighter_1", "Transported goods per commodity per scenario (y) on Freighter 1")
plot_y(y_init, y_adapt, "freighter_2", "Transported goods per commodity per scenario (y) on Freighter 2")