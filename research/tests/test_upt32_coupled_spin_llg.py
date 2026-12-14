import unittest
from research.one_time_field.upt32_coupled_spin_llg import (
    energy, effective_fields, initial_spins, norm, simulate, velocity,
)


class UPT32CoupledSpinTests(unittest.TestCase):
    def test_initial_spins_are_unit_length(self):
        self.assertTrue(all(abs(norm(m)-1.0) < 1e-12 for m in initial_spins(5)))

    def test_effective_field_contains_exchange_neighbors(self):
        spins = initial_spins(4)
        fields = effective_fields(spins, field_strength=1.0, exchange=0.3)
        self.assertEqual(len(fields), 4)
        self.assertNotEqual(fields[0], (0.0, 0.0, 1.0))

    def test_llg_velocity_is_tangent_to_each_spin(self):
        spins = initial_spins(4)
        v = velocity(spins, alpha=0.3)
        for m, dm in zip(spins, v):
            self.assertAlmostEqual(sum(a*b for a,b in zip(m,dm)), 0.0, places=12)

    def test_zero_damping_is_pure_precession(self):
        spins = initial_spins(4)
        full = velocity(spins, alpha=0.0)
        damp_only = velocity(spins, alpha=0.0, include_precession=False)
        self.assertTrue(all(sum(x*x for x in row) < 1e-24 for row in damp_only))
        self.assertTrue(any(sum(x*x for x in row) > 1e-8 for row in full))

    def test_energy_does_not_increase_significantly_under_llg(self):
        result = simulate(alpha=0.5, dt=0.0005, steps=1000)
        self.assertLessEqual(result["final_energy"], result["initial_energy"]+1e-9)
        self.assertLess(result["max_spin_norm_error"], 1e-9)

    def test_invalid_ring_rejected(self):
        with self.assertRaises(ValueError):
            initial_spins(2)


if __name__ == "__main__":
    unittest.main()
