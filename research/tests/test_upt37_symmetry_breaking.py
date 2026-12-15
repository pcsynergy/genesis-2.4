import unittest
from research.one_time_field.upt37_symmetry_breaking import (
    initial_spins, uniform_fields, isotropic_couplings, rates,
    audit_symmetry_breaking,
)


class UPT37SymmetryBreakingTests(unittest.TestCase):
    def test_energy_conserved_for_static_conservative_precession(self):
        cases = audit_symmetry_breaking()
        for result in cases.values():
            if result is cases["symmetric_damped"]:
                continue
            self.assertAlmostEqual(result["energy_rate"], 0.0, places=11)
            self.assertAlmostEqual(result["predicted_energy_rate"], 0.0, places=11)

    def test_energy_dissipation_identity_survives_symmetry_breaking(self):
        spins = initial_spins(6)
        fields = tuple((0.1*i, -0.03*i, 0.7+0.11*i) for i in range(6))
        tensors = tuple(((0.4,0.02,0.0),(0.02,0.2,0.01),(0.0,0.01,0.1))
                        for _ in range(6))
        result = rates(spins, fields, tensors, alpha=0.4)
        self.assertLess(result["energy_rate"], 0.0)
        self.assertAlmostEqual(result["energy_rate"],
                               result["predicted_energy_rate"], places=11)

    def test_total_magnetization_norm_survives_symmetric_precession(self):
        result = rates(initial_spins(5), uniform_fields(5),
                       isotropic_couplings(5), alpha=0.0)
        self.assertAlmostEqual(result["magnetization_squared_rate"], 0.0, places=11)

    def test_nonuniform_field_breaks_total_magnetization_norm_invariant(self):
        result = audit_symmetry_breaking()["nonuniform_field_undamped"]
        self.assertGreater(abs(result["magnetization_squared_rate"]), 1e-7)

    def test_anisotropic_exchange_breaks_total_magnetization_norm_invariant(self):
        result = audit_symmetry_breaking()["anisotropic_exchange_undamped"]
        self.assertGreater(abs(result["magnetization_squared_rate"]), 1e-7)

    def test_spin_length_is_preserved_instantaneously(self):
        for result in audit_symmetry_breaking().values():
            self.assertLess(result["max_spin_norm_rate"], 1e-12)

    def test_invalid_shapes_rejected(self):
        with self.assertRaises(ValueError):
            rates(((1,0,0),(0,1,0)), (), ())


if __name__ == "__main__":
    unittest.main()
