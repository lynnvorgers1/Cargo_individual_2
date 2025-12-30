\ Model Two_Stage_Stochastic
\ LP format - for model browsing. Use MPS format to capture full model detail.
\ Signature: 0x819f8b5c541e0c28
Maximize
  - 1.8 x[freighter_1,electronics] - 1.8 x[freighter_1,fresh]
   - 1.8 x[freighter_1,express] - 2.2 x[freighter_2,electronics]
   - 2.2 x[freighter_2,fresh] - 2.2 x[freighter_2,express]
   + 2 y[freighter_1,electronics,low] + 5 y[freighter_1,electronics,medium]
   + 3 y[freighter_1,electronics,high] + 1.6 y[freighter_1,fresh,low]
   + 4 y[freighter_1,fresh,medium] + 2.4 y[freighter_1,fresh,high]
   + 2.4 y[freighter_1,express,low] + 6 y[freighter_1,express,medium]
   + 3.6 y[freighter_1,express,high] + 2 y[freighter_2,electronics,low]
   + 5 y[freighter_2,electronics,medium]
   + 3 y[freighter_2,electronics,high] + 1.6 y[freighter_2,fresh,low]
   + 4 y[freighter_2,fresh,medium] + 2.4 y[freighter_2,fresh,high]
   + 2.4 y[freighter_2,express,low] + 6 y[freighter_2,express,medium]
   + 3.6 y[freighter_2,express,high] - 0.8 z[electronics,low]
   - 2 z[electronics,medium] - 1.2 z[electronics,high] - 1.6 z[fresh,low]
   - 4 z[fresh,medium] - 2.4 z[fresh,high] - 2.4 z[express,low]
   - 6 z[express,medium] - 3.6 z[express,high]
Subject To
 weight_cap_freighter_1: 10 x[freighter_1,electronics]
   + 8 x[freighter_1,fresh] + 5 x[freighter_1,express] <= 20000
 volume_cap_freighter_1: 0.08 x[freighter_1,electronics]
   + 0.06 x[freighter_1,fresh] + 0.03 x[freighter_1,express] <= 100
 weight_cap_freighter_2: 10 x[freighter_2,electronics]
   + 8 x[freighter_2,fresh] + 5 x[freighter_2,express] <= 30000
 volume_cap_freighter_2: 0.08 x[freighter_2,electronics]
   + 0.06 x[freighter_2,fresh] + 0.03 x[freighter_2,express] <= 150
 plan_limit_freighter_1_electronics_low: - x[freighter_1,electronics]
   + y[freighter_1,electronics,low] <= 0
 plan_limit_freighter_1_electronics_medium: - x[freighter_1,electronics]
   + y[freighter_1,electronics,medium] <= 0
 plan_limit_freighter_1_electronics_high: - x[freighter_1,electronics]
   + y[freighter_1,electronics,high] <= 0
 plan_limit_freighter_1_fresh_low: - x[freighter_1,fresh]
   + y[freighter_1,fresh,low] <= 0
 plan_limit_freighter_1_fresh_medium: - x[freighter_1,fresh]
   + y[freighter_1,fresh,medium] <= 0
 plan_limit_freighter_1_fresh_high: - x[freighter_1,fresh]
   + y[freighter_1,fresh,high] <= 0
 plan_limit_freighter_1_express_low: - x[freighter_1,express]
   + y[freighter_1,express,low] <= 0
 plan_limit_freighter_1_express_medium: - x[freighter_1,express]
   + y[freighter_1,express,medium] <= 0
 plan_limit_freighter_1_express_high: - x[freighter_1,express]
   + y[freighter_1,express,high] <= 0
 plan_limit_freighter_2_electronics_low: - x[freighter_2,electronics]
   + y[freighter_2,electronics,low] <= 0
 plan_limit_freighter_2_electronics_medium: - x[freighter_2,electronics]
   + y[freighter_2,electronics,medium] <= 0
 plan_limit_freighter_2_electronics_high: - x[freighter_2,electronics]
   + y[freighter_2,electronics,high] <= 0
 plan_limit_freighter_2_fresh_low: - x[freighter_2,fresh]
   + y[freighter_2,fresh,low] <= 0
 plan_limit_freighter_2_fresh_medium: - x[freighter_2,fresh]
   + y[freighter_2,fresh,medium] <= 0
 plan_limit_freighter_2_fresh_high: - x[freighter_2,fresh]
   + y[freighter_2,fresh,high] <= 0
 plan_limit_freighter_2_express_low: - x[freighter_2,express]
   + y[freighter_2,express,low] <= 0
 plan_limit_freighter_2_express_medium: - x[freighter_2,express]
   + y[freighter_2,express,medium] <= 0
 plan_limit_freighter_2_express_high: - x[freighter_2,express]
   + y[freighter_2,express,high] <= 0
 demand_electronics_low: y[freighter_1,electronics,low]
   + y[freighter_2,electronics,low] + z[electronics,low] = 800
 demand_electronics_medium: y[freighter_1,electronics,medium]
   + y[freighter_2,electronics,medium] + z[electronics,medium] = 1200
 demand_electronics_high: y[freighter_1,electronics,high]
   + y[freighter_2,electronics,high] + z[electronics,high] = 1500
 demand_fresh_low: y[freighter_1,fresh,low] + y[freighter_2,fresh,low]
   + z[fresh,low] = 500
 demand_fresh_medium: y[freighter_1,fresh,medium]
   + y[freighter_2,fresh,medium] + z[fresh,medium] = 700
 demand_fresh_high: y[freighter_1,fresh,high] + y[freighter_2,fresh,high]
   + z[fresh,high] = 1000
 demand_express_low: y[freighter_1,express,low]
   + y[freighter_2,express,low] + z[express,low] = 300
 demand_express_medium: y[freighter_1,express,medium]
   + y[freighter_2,express,medium] + z[express,medium] = 500
 demand_express_high: y[freighter_1,express,high]
   + y[freighter_2,express,high] + z[express,high] = 700
Bounds
Generals
 x[freighter_1,electronics] x[freighter_1,fresh] x[freighter_1,express]
 x[freighter_2,electronics] x[freighter_2,fresh] x[freighter_2,express]
 y[freighter_1,electronics,low] y[freighter_1,electronics,medium]
 y[freighter_1,electronics,high] y[freighter_1,fresh,low]
 y[freighter_1,fresh,medium] y[freighter_1,fresh,high]
 y[freighter_1,express,low] y[freighter_1,express,medium]
 y[freighter_1,express,high] y[freighter_2,electronics,low]
 y[freighter_2,electronics,medium] y[freighter_2,electronics,high]
 y[freighter_2,fresh,low] y[freighter_2,fresh,medium]
 y[freighter_2,fresh,high] y[freighter_2,express,low]
 y[freighter_2,express,medium] y[freighter_2,express,high]
 z[electronics,low] z[electronics,medium] z[electronics,high] z[fresh,low]
 z[fresh,medium] z[fresh,high] z[express,low] z[express,medium]
 z[express,high]
End
