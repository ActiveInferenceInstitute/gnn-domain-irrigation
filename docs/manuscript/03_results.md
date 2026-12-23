# Results

Primary evidence is shown in [@fig:results], secondary comparison in [@fig:sensitivity] and gate verification in [@fig:checks].

Local exploratory synthetic canal study for GNN Research Study 13. No remote write or public release occurred.

## Gate checks

- Season rows: **36**; all water balances close: **True** (max residual 1.776e-15).
- Known drought stress: equal-shares downstream shortfall below self-interested in all scenarios: **True**; conditional cooperation below self-interested: **True**.

## Scenario comparison (mean across normal, drought and wet synthetic seasons)

| Scenario | Policy | Yield ratio | Total shortfall | Downstream shortfall | Contribution persistence | Excess waste |
|---|---|---:|---:|---:|---:|---:|
| low-adv_low-acc | self_interested | 0.8605 | 184.14 | 180.23 | 0.000 | 0.00 |
| low-adv_low-acc | equal_shares | 0.8613 | 183.04 | 71.56 | 1.000 | 0.00 |
| low-adv_low-acc | conditional_cooperation | 0.8544 | 192.16 | 120.07 | 0.572 | 0.00 |
| low-adv_high-acc | self_interested | 0.8605 | 184.14 | 180.23 | 0.000 | 0.00 |
| low-adv_high-acc | equal_shares | 0.8613 | 183.04 | 71.56 | 1.000 | 0.00 |
| low-adv_high-acc | conditional_cooperation | 0.8518 | 195.62 | 91.02 | 0.603 | 0.00 |
| high-adv_low-acc | self_interested | 0.7969 | 268.03 | 264.12 | 0.000 | 202.34 |
| high-adv_low-acc | equal_shares | 0.8613 | 183.04 | 71.56 | 1.000 | 0.00 |
| high-adv_low-acc | conditional_cooperation | 0.8544 | 192.16 | 120.07 | 0.572 | 0.00 |
| high-adv_high-acc | self_interested | 0.7969 | 268.03 | 264.12 | 0.000 | 202.34 |
| high-adv_high-acc | equal_shares | 0.8613 | 183.04 | 71.56 | 1.000 | 0.00 |
| high-adv_high-acc | conditional_cooperation | 0.8518 | 195.62 | 91.02 | 0.603 | 0.00 |

## Known drought stress deltas (downstream shortfall difference)

| Scenario | Equal − self | Conditional − self |
|---|---:|---:|
| low-adv_low-acc | -273.85 | -155.38 |
| low-adv_high-acc | -273.85 | -226.40 |
| high-adv_low-acc | -381.81 | -263.35 |
| high-adv_high-acc | -381.81 | -334.37 |

## Interpretation boundary

Synthetic two-user canal with modeled inflow, maintenance effects and noisy reporting; not calibrated to a real watershed. The known stress check is a controlled drought-season replay; preferences are modeled, not inferred from field-game data.
