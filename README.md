# Irrigation commons and water rights: what keeps downstream users in a shared system?

**Status: unreleased research preprint; no DOI assigned.** Publication-ready manuscript for Irrigation commons and water rights in the Active Inference Institute GNN domain series, with the verified pilot code, pinned evidence, tests, historical receipt, six-chapter manuscript and tracked PDF, HTML and offline receipt.

## Question

What keeps downstream users in a shared system?

## Findings

- **36 season rows**; all water balances close (max residual **1.776e-15**).
- **Known drought stress:** equal-shares downstream shortfall is below
  self-interested in every scenario (−273.85 to −381.81 season units);
  conditional cooperation is also below self-interested (−155.38 to −334.37).
- Under low advantage, self-interested downstream shortfall is 180.2 vs 71.6
  for equal shares (means across seasons); under high advantage, self-interested
  wastes 202.3 units upstream and downstream shortfall rises to 264.1.
- Equal shares has contribution persistence 1.0; conditional cooperation
  0.57–0.60; self-interested 0.0. Higher reporting accuracy improves conditional
  cooperation's target (low-advantage downstream shortfall 120.1 → 91.0).
- Full tables: evidence/report.md (`evidence/report.md`), analysis.json (`evidence/analysis.json`).

## Reproduce

```sh
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh evidence
PYTHON=python3.15 sh run.sh paper   # requires TEMPLATE_ROOT pinned Template checkout
```

`sh run.sh check` runs the pilot tests plus publication checks. `sh run.sh evidence` verifies the committed evidence manifest and source hashes. The tracked artifacts are `paper/gnn-domain-irrigation.pdf`, `paper/gnn-domain-irrigation.html` and `paper/receipt.json`.

## Scope and boundary

Publish a simulation of rule changes informed by field games. Separate physical scarcity from beliefs about compliance. Report the distribution of outcomes under multiple equity criteria.

See `docs/review.md` and `docs/claims.md` for limitations and claim provenance. Data and software provenance follow citation and FAIR-data practice.
