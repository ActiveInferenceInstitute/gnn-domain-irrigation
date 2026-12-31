# Irrigation commons and water rights: what keeps downstream users in a shared system?

[Read the paper](paper/gnn-domain-irrigation.pdf) · [Manuscript source](docs/manuscript/) · [Reproduce the work](docs/release.md) · [Evidence](evidence/) · [Source release v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-irrigation/tree/v2026.12.23)

Daniel Ari Friedman · Active Inference Institute · [daniel@activeinference.institute](mailto:daniel@activeinference.institute)

**Preprint** · [DOI 10.5281/zenodo.25580007](https://doi.org/10.5281/zenodo.25580007) · [Concept DOI 10.5281/zenodo.25580006](https://doi.org/10.5281/zenodo.25580006) · [Zenodo record 25580007](https://zenodo.org/records/25580007) · [alphaXiv AI Track discussion](https://www.alphaxiv.org/abs/2612.irrigation-commons-downstream-water-rights) · [Source release v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-irrigation/releases/tag/v2026.12.23) · [Offline HTML](paper/gnn-domain-irrigation.html) · [Source on main](https://github.com/ActiveInferenceInstitute/gnn-domain-irrigation/tree/main)

**Status: published research preprint; DOI [10.5281/zenodo.25580007](https://doi.org/10.5281/zenodo.25580007) · Source release [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-irrigation/tree/v2026.12.23).** Publication-ready manuscript for Irrigation commons and water rights in the Active Inference Institute GNN domain series, with the verified pilot code, pinned evidence, tests, historical receipt, six-chapter manuscript and tracked PDF, HTML and offline receipt.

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

### Replay after the pilot gate correction

The published manifest and its source hashes describe the original release.
`replay.json` binds that manifest to the current source hashes. Run
`sh run.sh evidence` to check both bindings and `sh run.sh verify` to regenerate
the pilot in a temporary directory and compare the outputs byte for byte.
To reproduce the receipt, use the `code_files` from a fresh
`python -m irrigation_study.study run --out NEW_DIRECTORY` manifest and the SHA-256
of the published `evidence/manifest.json`. Confirm all evidence hashes match
before updating the replay receipt.
