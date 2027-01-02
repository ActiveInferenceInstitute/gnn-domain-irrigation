# Methods

- **Question:** What keeps downstream users in a shared canal system?
- **Fixed synthetic protocol:** two users, needs upstream 6/downstream 5,
  120 days per normal/drought/wet season (seeds 13100/13200/13300), base
  conveyance loss 0.15 reduced 0.04 per maintaining user (floor 0.07),
  advantage bonus 2 upstream claim units, noisy shortage signal accuracy
  0.55/0.95. Four scenarios × three seasons × three policies = 36 rows.
- Each season's daily inflow is its mean plus
  its listed amplitude multiplied by `sin(2*pi*day/60)`, plus seeded normal
  noise with standard deviation 0.8. Values are floored at 1.0. The normal,
  drought and wet amplitudes are 2.0, 1.2 and 2.5, respectively. The archived
  `evidence/protocol.json` seed note gives 2 as a fixed amplitude. The implementation
  used the season-specific amplitudes throughout, so this correction changes
  the description only.
- **Gate satisfied locally:** every daily water balance closes; the known
  drought stress case has lower downstream shortfall under equal shares than
  self-interested policy in all four scenarios, and conditional cooperation
  also improves on self-interest.
- **Findings:** self-interest at high advantage wastes 202.3 units upstream and
  raises downstream shortfall; equal shares persistently contributes (1.0)
  and achieves the lowest downstream shortfall; conditional cooperation
  improves with reporting accuracy but contributes less consistently
  (0.57–0.60). Yield ratios differ only slightly (0.7969–0.8613) while
  distributional shortfall differs sharply.
- **Out of scope:** real watershed calibration, field-game preferences, real
  allocation/flow data and equity weights. Synthetic protocol only.
- **Boundary:** no remote/public/archive action; original receipts preserved.
