"""UPT-25 evidence audit tests."""
import unittest
from research.one_time_field.upt25_completion_audit import completion_audit


class UPT25CompletionAuditTests(unittest.TestCase):
    def test_audit_contains_milestones_17_through_24(self):
        audit = completion_audit()
        self.assertEqual(
            [item["id"] for item in audit["milestones"]],
            [f"UPT-{n}" for n in range(17, 25)],
        )

    def test_negative_jacobi_result_is_preserved(self):
        self.assertIn("UPT-22", completion_audit()["negative_results"])

    def test_empirical_validation_is_not_claimed(self):
        audit = completion_audit()
        self.assertFalse(audit["empirically_validated"])
        self.assertFalse(audit["physical_theory_complete"])

    def test_physical_blockers_are_explicit(self):
        audit = completion_audit()
        self.assertGreaterEqual(len(audit["unresolved_physical_requirements"]), 8)
        self.assertEqual(
            audit["decision"],
            "mathematical_phase_complete; physical_validation_blocked",
        )


if __name__ == "__main__":
    unittest.main()
