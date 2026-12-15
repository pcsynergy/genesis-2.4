import unittest
from research.one_time_field.upt32_coupled_spin_llg import initial_spins
from research.one_time_field.upt36_global_invariants import (
    audit_global_invariants, energy_rate_identity,
    magnetization_squared_rate, exchange_energy_rate,
)


class UPT36GlobalInvariantTests(unittest.TestCase):
    def test_precessional_energy_is_conserved(self):
        result = audit_global_invariants(initial_spins(5), exchange=0.37, alpha=0.0)
        self.assertAlmostEqual(result["energy_rate"], 0.0, places=12)
        self.assertAlmostEqual(result["energy_rate_identity"], 0.0, places=12)

    def test_damping_makes_total_energy_nonincreasing(self):
        result = audit_global_invariants(initial_spins(5), exchange=0.37, alpha=0.4)
        self.assertLess(result["energy_rate"], 0.0)
        self.assertAlmostEqual(result["energy_rate"],
                               result["energy_rate_identity"], places=12)

    def test_energy_rate_matches_identity_across_damping(self):
        spins = initial_spins(6)
        for alpha in (0.0, 0.1, 0.5, 2.0):
            result = audit_global_invariants(spins, exchange=0.31, alpha=alpha)
            self.assertAlmostEqual(result["energy_rate"],
                                   energy_rate_identity(
                                       spins, exchange=0.31, alpha=alpha),
                                   places=12)

    def test_total_magnetization_squared_conserved_in_precession(self):
        self.assertAlmostEqual(magnetization_squared_rate(
            initial_spins(5), field_strength=1.2, exchange=0.43, alpha=0.0),
            0.0, places=12)

    def test_exchange_energy_is_conserved_in_symmetric_precession(self):
        self.assertAlmostEqual(exchange_energy_rate(
            initial_spins(5), exchange=0.37, alpha=0.0), 0.0, places=12)

    def test_magnetization_norm_not_generally_conserved_with_damping(self):
        self.assertGreater(abs(magnetization_squared_rate(
            initial_spins(5), exchange=0.37, alpha=0.4)), 1e-8)


if __name__ == "__main__":
    unittest.main()
