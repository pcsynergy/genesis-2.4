import unittest
from research.one_time_field.upt32_coupled_spin_llg import initial_spins
from research.one_time_field.upt33_local_sphere_gradient import (
    local_constraint_audit, local_tangent_projection, reduced_velocity,
)


class UPT33LocalSphereTests(unittest.TestCase):
    def test_projection_is_tangent(self):
        m = initial_spins(4)[0]
        p = local_tangent_projection(m, (0.3, -0.2, 0.7))
        self.assertAlmostEqual(sum(a*b for a,b in zip(m,p)), 0.0, places=12)

    def test_local_norm_rates_vanish(self):
        audit = local_constraint_audit()
        self.assertLess(audit["max_abs_local_norm_rate"], 1e-12)

    def test_energy_rate_is_nonpositive(self):
        audit = local_constraint_audit(alpha=0.7)
        self.assertLessEqual(audit["energy_rate"], 1e-12)

    def test_reduced_velocity_scales_with_damping_coefficient(self):
        spins = initial_spins(4)
        v1 = reduced_velocity(spins, alpha=0.5)
        v2 = reduced_velocity(spins, alpha=2.0)
        # alpha/(1+alpha^2) is equal at 0.5 and 2.0
        for a,b in zip(v1,v2):
            for x,y in zip(a,b):
                self.assertAlmostEqual(x,y,places=12)

    def test_audit_marks_constraint_distinction(self):
        audit = local_constraint_audit()
        self.assertTrue(audit["not_upt28_global_constraint"])
        self.assertEqual(audit["constraint_count"], 4)


if __name__ == "__main__":
    unittest.main()
