"""UPT-18 graph-derived operator tests."""
import unittest
from research.one_time_field.upt18_graph_operators import graph_generic_dynamics


class UPT18GraphTests(unittest.TestCase):
    def test_degeneracy_conditions_follow_from_graph_projection(self):
        r=graph_generic_dynamics()
        self.assertLess(r["energy_degeneracy_residual"],1e-12)
        self.assertLess(r["entropy_degeneracy_residual"],1e-12)

    def test_reversible_operator_is_antisymmetric(self):
        self.assertLess(graph_generic_dynamics()["poisson_antisymmetry_residual"],1e-12)

    def test_friction_operator_is_symmetric(self):
        self.assertLess(graph_generic_dynamics()["friction_symmetry_residual"],1e-12)

    def test_both_sectors_are_active(self):
        r=graph_generic_dynamics()
        self.assertGreater(sum(v*v for v in r["reversible_velocity"]),0.0)
        self.assertGreater(sum(v*v for v in r["dissipative_velocity"]),0.0)

    def test_energy_conserved_entropy_produced(self):
        r=graph_generic_dynamics()
        self.assertAlmostEqual(r["energy_rate"],0.0,places=12)
        self.assertGreater(r["entropy_rate"],0.0)

if __name__=="__main__": unittest.main()
