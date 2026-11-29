"""UPT-24 periodic graph-to-continuum refinement tests."""
import unittest
from research.one_time_field.upt24_continuum_operator import (
    refinement_case, run_refinement, observed_order,
)


class UPT24ContinuumOperatorTests(unittest.TestCase):
    def test_first_derivative_and_laplacian_errors_decrease(self):
        rows = run_refinement()
        for key in ("first_derivative_relative_error", "laplacian_relative_error"):
            values = [r[key] for r in rows]
            self.assertTrue(all(values[i+1] < values[i] for i in range(len(values)-1)))

    def test_second_order_convergence(self):
        rows = run_refinement()
        for key in ("first_derivative_relative_error", "laplacian_relative_error"):
            errors = [r[key] for r in rows]
            orders = [observed_order(errors[i], errors[i+1]) for i in range(len(errors)-1)]
            for order in orders:
                self.assertGreater(order, 1.9)
                self.assertLess(order, 2.1)

    def test_refinement_values_are_finite_and_positive(self):
        for r in run_refinement():
            self.assertGreater(r["spacing"], 0.0)
            self.assertGreater(r["first_derivative_relative_error"], 0.0)
            self.assertGreater(r["laplacian_relative_error"], 0.0)

    def test_rejects_invalid_mode(self):
        with self.assertRaises(ValueError):
            refinement_case(16, 8)


if __name__ == "__main__":
    unittest.main()
