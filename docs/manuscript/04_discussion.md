# Discussion

## What the evidence supports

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

The comparison is bounded by the recorded gate and release boundary: Publish a simulation of rule changes informed by field games. Separate physical scarcity from beliefs about compliance. Report the distribution of outcomes under multiple equity criteria.

## Relation to prior work and program context

The anchors recorded for this study @anchor13x1 provide the domain framing; methodological and provenance practice follows [@morris2019simulation; @nosek2018preregistration; @gnnsoftware; @ontologyvfive; @fepsoftware]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.

## Threats to validity and limitations

Synthetic canal, modeled inflow/preferences and maintenance effects; not
calibrated to a real watershed or field-game dataset. No real water-rights or
policy claim follows. See docs/review.md (`docs/review.md`).

## Implications and next tests

The study's scale path is: Start with an upstream and a downstream user maintaining a canal. Add households, tributaries, seasonal supply and competing allocation rules over several years. Next tests should preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives under matched budgets.

A separate sensitivity arm could use a pinned
[GEO_INFER daily USGS discharge series](https://github.com/ActiveInferenceInstitute/GEO_INFER/tree/c5960e250a36add265888c67f4fa25c17ad0663e/GEO-INFER-ACT/examples/gauges)
to vary external water supply. A declared scaling rule would map river discharge
to the model's inflow units. The series was not used in this pilot and contains
no observations of canal delivery, maintenance, or user preferences.

## Conclusion

Irrigation commons and water rights is a verified, reproducible local study. Its headline results, gate checks and limitations are recorded in the committed evidence and summarized in the results; empirical and deployment claims remain outside this pilot unless independently validated.
