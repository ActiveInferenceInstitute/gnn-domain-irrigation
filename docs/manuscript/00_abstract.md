# Abstract

**Context.** Irrigation commons and water rights: what keeps downstream users in a shared system? This study addresses **What keeps downstream users in a shared system?** within the Active Inference Institute GNN program, field: Institutions.

**Approach.** - Synthetic two-user canal (upstream/downstream) over three 120-day seasons
  (normal, drought, wet) and four scenarios: upstream advantage low/high ×
  noisy reporting accuracy 0.55/0.95.
- Policies: `self_interested` (upstream claims need plus advantage bonus; no
  maintenance), `equal_shares` (half-flow cap; daily maintenance), and
  `conditional_cooperation` (fair-share restraint on noisy shortage signal;
  maintenance after fair prior days).
- Daily water accounting: inflow = upstream withdrawal + conveyance loss +
  downstream available; downstream withdrawal + unused spill = available.
  Maintenance lowers conveyance loss; excess upstream claim is reported as
  excess waste.

**Findings.** - **36 season rows**; all water balances close (max residual **1.776e-15**).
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

**Scope.** Synthetic canal, modeled inflow/preferences and maintenance effects; not
calibrated to a real watershed or field-game dataset. No real water-rights or
policy claim follows. See docs/review.md (`docs/review.md`).

**Outlook.** The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].

**Keywords:** institutions; paired simulation; evidence registry; reproducibility
