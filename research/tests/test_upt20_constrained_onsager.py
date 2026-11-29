"""UPT-20 constrained Onsager derivation tests."""
import unittest
from research.one_time_field.upt20_constrained_onsager import (
    constrained_onsager_operator, derive_graph_dynamics,
)


class UPT20ConstrainedOnsagerTests(unittest.TestCase):
    def test_graph_cases_satisfy_energy_and_entropy_identities(self):
        for n in (3, 4, 5, 8, 12):
            with self.subTest(n=n):
                r = derive_graph_dynamics(n)
                self.assertAlmostEqual(r["energy_rate"], 0.0, places=10)
                self.assertGreater(r["entropy_rate"], 0.0)
                self.assertLess(r["energy_constraint_residual"], 1e-10)
                self.assertLess(r["entropy_casimir_residual"], 1e-10)

    def test_onsager_kkt_stationarity(self):
        for n in (3, 4, 7):
            self.assertLess(derive_graph_dynamics(n)["onsager_stationarity_residual"], 1e-10)

    def test_friction_is_symmetric_and_poisson_is_skew(self):
        for n in (3, 6, 10):
            r = derive_graph_dynamics(n)
            self.assertLess(r["friction_symmetry_residual"], 1e-12)
            self.assertLess(r["poisson_skew_residual"], 1e-12)

    def test_both_sectors_are_active(self):
        for n in (3, 4, 8):
            r = derive_graph_dynamics(n)
            self.assertGreater(sum(x*x for x in r["reversible_velocity"]), 0.0)
            self.assertGreater(sum(x*x for x in r["dissipative_velocity"]), 0.0)

    def test_rejects_singular_or_indefinite_mobility(self):
        with self.assertRaises(ValueError):
            constrained_onsager_operator((1, -1), ((1, 2), (2, 1)))
        with self.assertRaises(ValueError):
            constrained_onsager_operator((1, -1), ((1, 0), (0, 0)))

    def test_rejects_zero_energy_gradient(self):
        with self.assertRaises(ValueError):
            constrained_onsager_operator((0, 0), ((1, 0), (0, 1)))


if __name__ == "__main__":
    unittest.main()
