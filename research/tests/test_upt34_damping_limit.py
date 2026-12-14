import math
import unittest
from research.one_time_field.upt34_damping_limit import compare_at_state


class UPT34DampingLimitTests(unittest.TestCase):
    def test_precession_to_damping_ratio_is_inverse_alpha(self):
        result = compare_at_state(alphas=(0.1, 1.0, 10.0, 100.0))
        for row in result["rows"]:
            self.assertAlmostEqual(row["precession_to_damping_ratio"],
                                   1.0/row["alpha"], places=10)

    def test_direction_error_shrinks_with_damping(self):
        result = compare_at_state(alphas=(1.0, 10.0, 100.0))
        errors = [row["direction_error_rad"] for row in result["rows"]]
        self.assertTrue(errors[0] > errors[1] > errors[2] > 0)

    def test_relative_residual_to_full_decreases(self):
        result = compare_at_state(alphas=(0.1, 1.0, 10.0, 100.0))
        residuals = [row["relative_residual_to_full"] for row in result["rows"]]
        self.assertTrue(all(a > b for a,b in zip(residuals,residuals[1:])))

    def test_no_empirical_claim(self):
        self.assertFalse(compare_at_state()["physical_validation"])


if __name__ == "__main__":
    unittest.main()
