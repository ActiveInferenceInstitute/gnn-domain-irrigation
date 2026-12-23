import json
import tempfile
import unittest
from pathlib import Path

from irrigation_study import study
from irrigation_study.core import POLICIES, SCENARIOS, SEASONS


class IrrigationStudyTests(unittest.TestCase):
    def test_protocol_mentions_all_scenarios_and_policies(self):
        protocol = study.collect_protocol()
        self.assertEqual(len(protocol["synthetic_input"]["scenarios"]), len(SCENARIOS))
        self.assertEqual(len(protocol["synthetic_input"]["seasons"]), len(SEASONS))
        self.assertEqual(set(protocol["synthetic_input"]["policies"]), set(POLICIES))
        self.assertIn("not calibrated", " ".join(protocol["limitations"]))

    def test_generate_and_verify_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "evidence"
            study.generate_all(target)
            analysis = json.loads((target / "analysis.json").read_text())
            gate = analysis["gate_checks"]
            self.assertTrue(gate["pilot_gate_satisfied"])
            self.assertTrue(gate["all_water_balances_close"])
            self.assertTrue(gate["known_drought_stress_equal_below_self"])
            self.assertTrue(gate["known_drought_stress_conditional_below_self"])
            self.assertEqual(gate["rows"], 36)
            old = study.EVIDENCE_DIR
            try:
                study.EVIDENCE_DIR = target
                result = study.verify_existing()
                self.assertTrue(result["ok"])
                self.assertEqual(result["replayed_files"], 4)
            finally:
                study.EVIDENCE_DIR = old


if __name__ == "__main__":
    unittest.main()
