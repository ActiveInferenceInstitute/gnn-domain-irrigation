# Introduction

Publish a simulation of rule changes informed by field games. Separate physical scarcity from beliefs about compliance. Report the distribution of outcomes under multiple equity criteria.

This paper reports **Irrigation commons and water rights** in the GNN program's Resource allocation track at stage `Extend`. The motivating question is: **What keeps downstream users in a shared system?** The study tests the comparison "Vary upstream advantage and reporting accuracy. Compare equal shares, conditional cooperation and self-interested policies. Measure downstream shortfall, total yield and contribution persistence at fixed inflow." in a bounded local design.

**Research questions and contributions.** The pilot builds: - Synthetic two-user canal (upstream/downstream) over three 120-day seasons
  (normal, drought, wet) and four scenarios: upstream advantage low/high ×
  noisy reporting accuracy 0.55/0.95.
- Policies: `self_interested` (upstream claims need plus advantage bonus; no
  maintenance), `equal_shares` (half-flow cap; daily maintenance), and
  `conditional_cooperation` (fair-share restraint on noisy shortage signal;
  maintenance after fair prior days).
- Daily water accounting: inflow = upstream withdrawal + conveyance loss +
  downstream available; downstream withdrawal + unused spill = available.
  Maintenance lowers conveyance loss; excess upstream claim is reported as
  excess waste. It retains all local evidence and reports limitations and release boundaries explicitly.

## Relation to prior work

The study is anchored in the sources recorded with the proposal @anchor13x1 and follows simulation-study, preregistration, FAIR-data and software-citation practice [@morris2019simulation; @nosek2018preregistration; @gnnsoftware; @ontologyvfive; @fepsoftware]. These sources provide domain context and methodological discipline; they do not validate the synthetic pilot or imply field performance.

## Design at a glance

The study design is summarized in [@fig:design].

| Element | Choice |
|:---|:---|
| Question | What keeps downstream users in a shared system? |
| Field / program | Institutions / Resource allocation |
| Mechanism | Infer available flow, maintenance quality and others’ willingness to contribute from deliveries and public accounts. Invest, request a reading or adjust simulated withdrawals. Declare group and individual preferences separately. |
| Comparison | Vary upstream advantage and reporting accuracy. Compare equal shares, conditional cooperation and self-interested policies. Measure downstream shortfall, total yield and contribution persistence at fixed inflow. |
| Data | Published field-game protocol where available and a documented synthetic canal model with inflow, conveyance losses, allocation rights and task costs. |

The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
