import unittest

from irrigation_study.core import (
    DAYS,
    POLICIES,
    SCENARIOS,
    SEASONS,
    inflow_series,
    run_season,
    signal_series,
)


class IrrigationCoreTests(unittest.TestCase):
    def test_inflow_series_deterministic_and_positive(self):
        for season in SEASONS:
            first = inflow_series(season)
            second = inflow_series(season)
            self.assertEqual(first, second)
            self.assertEqual(len(first), DAYS)
            self.assertTrue(all(v > 0 for v in first))
        drought = inflow_series(SEASONS[1])
        wet = inflow_series(SEASONS[2])
        self.assertLess(sum(drought) / DAYS, sum(wet) / DAYS)

    def test_signal_series_accuracy_changes_flips(self):
        season = SEASONS[1]
        high = signal_series(season, 0.95)
        low = signal_series(season, 0.55)
        self.assertEqual(len(high), DAYS)
        self.assertEqual(len(low), DAYS)
        self.assertNotEqual(high, low)
        self.assertTrue(all(v in (0, 1) for v in high + low))

    def test_every_policy_and_scenario_starts_within_bounds(self):
        for scenario in SCENARIOS:
            for season in SEASONS:
                for policy in POLICIES:
                    result = run_season(season, scenario, policy).metrics
                    self.assertTrue(result["water_balance_ok"])
                    self.assertLess(result["max_balance_error"], 1e-9)
                    self.assertGreaterEqual(result["yield_ratio"], 0.0)
                    self.assertLessEqual(result["yield_ratio"], 1.0)
                    self.assertGreaterEqual(result["downstream_shortfall"], 0.0)
                    self.assertGreaterEqual(result["contribution_persistence"], 0.0)
                    self.assertLessEqual(result["contribution_persistence"], 1.0)

    def test_drought_equal_shares_reduces_downstream_shortfall(self):
        scenario = SCENARIOS[0]
        season = SEASONS[1]
        self_interested = run_season(season, scenario, "self_interested").metrics
        equal = run_season(season, scenario, "equal_shares").metrics
        self.assertGreater(self_interested["downstream_shortfall"], 0)
        self.assertLess(equal["downstream_shortfall"], self_interested["downstream_shortfall"])
        self.assertGreater(equal["contribution_persistence"], 0)
        self.assertEqual(self_interested["contribution_persistence"], 0)

    def test_high_advantage_self_interested_takes_more(self):
        season = SEASONS[1]
        low = run_season(season, SCENARIOS[0], "self_interested").metrics
        high = run_season(season, SCENARIOS[2], "self_interested").metrics
        self.assertGreater(high["waste_excess"], low["waste_excess"])
        self.assertGreaterEqual(high["downstream_shortfall"], low["downstream_shortfall"])

    def test_water_components_sum_to_inflow(self):
        season = SEASONS[2]
        scenario = SCENARIOS[3]
        # Independently derive the season's total inflow from the same series the
        # simulator consumes. Each day satisfies
        # inflow = upstream_withdrawn + conveyance_loss + downstream_delivered + spill,
        # so the seasonal accounting components must sum to this total.
        expected_inflow = sum(inflow_series(season))
        for policy in POLICIES:
            with self.subTest(policy=policy):
                result = run_season(season, scenario, policy).metrics
                total = (
                    result["upstream_withdrawn"]
                    + result["conveyance_loss"]
                    + result["downstream_delivered"]
                    + result["spill"]
                )
                self.assertGreater(result["upstream_withdrawn"], 0)
                self.assertAlmostEqual(total, expected_inflow, places=6)
                self.assertLess(result["max_balance_error"], 1e-9)
                self.assertTrue(result["water_balance_ok"])

    def test_upstream_delivered_excludes_excess_waste(self):
        season = SEASONS[1]
        scenario = SCENARIOS[2]
        needed = DAYS * 6.0
        for policy in POLICIES:
            with self.subTest(policy=policy):
                result = run_season(season, scenario, policy).metrics
                self.assertLessEqual(result["upstream_delivered"], needed + 1e-9)
                self.assertGreaterEqual(result["upstream_withdrawn"], result["upstream_delivered"])
                self.assertAlmostEqual(
                    result["upstream_withdrawn"] - result["upstream_delivered"],
                    result["waste_excess"],
                    places=6,
                )
        self_interested = run_season(season, scenario, "self_interested").metrics
        self.assertLess(self_interested["upstream_delivered"], self_interested["upstream_withdrawn"])
        self.assertGreater(self_interested["waste_excess"], 0.0)


if __name__ == "__main__":
    unittest.main()
