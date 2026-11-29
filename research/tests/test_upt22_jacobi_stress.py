"""UPT-22 tests: naive scalar multiplier does not generalize universally."""
import unittest
from research.one_time_field.upt22_jacobi_stress import (
    naive_bracket_diagnostics, run_stress_test,
)


class UPT22JacobiStressTests(unittest.TestCase):
    def test_three_and_four_node_cycle_special_cases_pass(self):
        for n in (3, 4):
            self.assertLess(naive_bracket_diagnostics(n)["jacobi_residual"], 1e-12)

    def test_generic_multiplier_fails_jacobi_on_higher_rank_cycles(self):
        for n in (5, 6, 7, 8, 9):
            with self.subTest(n=n):
                self.assertGreater(naive_bracket_diagnostics(n)["jacobi_residual"], 1e-8)

    def test_stress_test_reports_all_sizes(self):
        self.assertEqual([r["n"] for r in run_stress_test()], [3, 4, 5, 6, 7, 8, 9])

    def test_rejects_invalid_state(self):
        with self.assertRaises(ValueError):
            naive_bracket_diagnostics(5, (1, 2))


if __name__ == "__main__":
    unittest.main()
