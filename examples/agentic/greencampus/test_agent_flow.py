import unittest
from agent_flow import detect_high_consumption, prepare_operator_action


class GreenCampusTests(unittest.TestCase):
    def test_detects_injected_high_reading(self):
        readings = [
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 11},
            {"asset_id": "B1-M1", "value": 9},
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 30},
        ]
        result = detect_high_consumption(readings, "B1-M1")
        self.assertTrue(result["is_anomaly_candidate"])
        self.assertIsNone(result["causal_claim"])

    def test_no_anomaly_means_no_action_proposal(self):
        readings = [
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 11},
            {"asset_id": "B1-M1", "value": 9},
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 10.2},
        ]
        result = detect_high_consumption(readings, "B1-M1")
        proposal = prepare_operator_action(result, ["METER-B1-001"])
        self.assertEqual(proposal["status"], "NO_ACTION")

    def test_proposal_requires_evidence_and_human_approval(self):
        readings = [
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 11},
            {"asset_id": "B1-M1", "value": 9},
            {"asset_id": "B1-M1", "value": 10},
            {"asset_id": "B1-M1", "value": 30},
        ]
        result = detect_high_consumption(readings, "B1-M1")
        with self.assertRaises(ValueError):
            prepare_operator_action(result, [])
        proposal = prepare_operator_action(result, ["METER-B1-001"])
        self.assertTrue(proposal["proposal"]["requires_human_approval"])
        self.assertEqual(proposal["proposal"]["action"], "inspect")


if __name__ == "__main__":
    unittest.main()
