import unittest
from agent_flow import aggregate_attendance, prepare_advisor_brief


class StudentPulseTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"student_id": "S-01", "cohort": "A", "attendance_pct": 80},
            {"student_id": "S-02", "cohort": "A", "attendance_pct": 90},
            {"student_id": "S-03", "cohort": "B", "attendance_pct": 20},
        ]

    def test_aggregate_returns_no_student_identifiers(self):
        result = aggregate_attendance(self.rows, ["A"], "A")
        self.assertEqual(result["mean_attendance_pct"], 85.0)
        self.assertNotIn("student_id", result)

    def test_cross_cohort_access_is_denied(self):
        with self.assertRaises(PermissionError):
            aggregate_attendance(self.rows, ["A"], "B")

    def test_briefing_requires_human_review_and_has_sources(self):
        aggregate = aggregate_attendance(self.rows, ["A"], "A")
        brief = prepare_advisor_brief(aggregate, [{
            "source_id": "GUIDE-001",
            "excerpt": "An advisor may discuss study planning.",
            "approved_for_use": True,
        }])
        self.assertTrue(brief["human_review_required"])
        self.assertIsNone(brief["decision"])
        self.assertTrue(all(x["source_ids"] for x in brief["observations"]))

    def test_unapproved_document_is_ignored(self):
        aggregate = aggregate_attendance(self.rows, ["A"], "A")
        brief = prepare_advisor_brief(aggregate, [{
            "source_id": "DOC-X", "excerpt": "Unapproved text", "approved_for_use": False
        }])
        self.assertEqual(len(brief["observations"]), 1)


if __name__ == "__main__":
    unittest.main()
