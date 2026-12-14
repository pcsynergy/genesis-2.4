"""UPT-31 tests: LLG invariants and structural comparison."""
import math
import unittest

from research.one_time_field.upt31_llg_compatibility import (
    compatibility_audit, dot, llg_terms, norm,
)


class UPT31LLGCompatibilityTests(unittest.TestCase):
    def test_magnitude_is_preserved_instantaneously(self):
        for alpha in (0.0, 0.01, 0.1, 1.0, 10.0):
            result = llg_terms((0.6, 0.0, 0.8), (0.0, 0.0, 1.0), alpha=alpha)
            self.assertAlmostEqual(result["norm_rate"], 0.0, places=12)

    def test_damping_reduces_zeeman_energy(self):
        for alpha in (0.01, 0.1, 1.0, 10.0):
            result = llg_terms((0.6, 0.0, 0.8), (0.0, 0.0, 1.0), alpha=alpha)
            self.assertLess(result["zeeman_energy_rate"], 0.0)

    def test_zero_damping_has_no_zeeman_dissipation(self):
        result = llg_terms((0.6, 0.0, 0.8), (0.0, 0.0, 1.0), alpha=0.0)
        self.assertAlmostEqual(result["zeeman_energy_rate"], 0.0, places=12)
        self.assertGreater(result["precession_norm"], 0.0)

    def test_precession_to_damping_ratio_is_inverse_alpha(self):
        for alpha in (0.01, 0.1, 1.0, 10.0):
            result = llg_terms((0.6, 0.0, 0.8), (0.0, 0.0, 1.0), alpha=alpha)
            ratio = result["precession_norm"] / result["damping_norm"]
            self.assertAlmostEqual(ratio, 1.0 / alpha, places=10)

    def test_high_damping_suppresses_relative_precession(self):
        audit = compatibility_audit(alphas=(1.0, 10.0, 100.0))
        ratios = [row["precession_to_damping_ratio"] for row in audit["rows"]]
        for actual, expected in zip(ratios, (1.0, 0.1, 0.01)):
            self.assertAlmostEqual(actual, expected, places=12)

    def test_audit_does_not_claim_physical_validation(self):
        audit = compatibility_audit()
        self.assertFalse(audit["physical_validation"])
        self.assertEqual(
            audit["upt28_comparison"]["classification"],
            "conditional_structural_analogy_not_equivalence",
        )

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            llg_terms((1.0, 0.0), (0.0, 0.0, 1.0))
        with self.assertRaises(ValueError):
            llg_terms((0.0, 0.0, 2.0), (0.0, 0.0, 1.0))
        with self.assertRaises(ValueError):
            llg_terms((0.0, 0.0, 1.0), (0.0, 0.0, 1.0), alpha=-1.0)


if __name__ == "__main__":
    unittest.main()
