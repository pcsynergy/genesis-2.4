"""UPT-29 synthetic observability and parameter-identification tests."""
import unittest
from research.one_time_field.upt29_identifiability import (
    identify_parameters, simulate_observations,
)


class UPT29IdentifiabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = simulate_observations(
            coupling=0.35, mobility_scale=1.0, noise_sigma=1e-4,
            seed=2901, steps=200, sample_every=10,
        )
        cls.result = identify_parameters(cls.data)

    def test_recovers_synthetic_parameters(self):
        self.assertAlmostEqual(self.result["fitted_coupling"], 0.35, delta=0.04)
        self.assertAlmostEqual(self.result["fitted_mobility_scale"], 1.0, delta=0.04)

    def test_full_model_improves_heldout_prediction_over_zero_coupling(self):
        self.assertGreater(self.result["heldout_rmse_improvement"], 0.0)

    def test_parameter_sensitivity_is_not_collinear(self):
        self.assertLess(abs(self.result["sensitivity_column_correlation"]), 0.95)

    def test_train_and_holdout_are_both_used(self):
        self.assertGreaterEqual(self.result["training_observations"], 5)
        self.assertGreaterEqual(self.result["heldout_observations"], 2)

    def test_rejects_invalid_noise_and_short_series(self):
        with self.assertRaises(ValueError):
            simulate_observations(0.35, 1.0, noise_sigma=-1)
        with self.assertRaises(ValueError):
            identify_parameters({"times": (0.0,), "observations": ((1.0,)*8,)})


if __name__ == "__main__":
    unittest.main()
