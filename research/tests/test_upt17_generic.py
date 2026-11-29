"""UPT-17 tests for GENERIC reversible/dissipative compatibility."""
import unittest
from research.one_time_field.upt17_generic import generic_dynamics, canonical_demo


class UPT17Tests(unittest.TestCase):
    def test_canonical_structure_satisfies_degeneracy(self):
        r=canonical_demo()
        self.assertTrue(r["structure_valid"])
        self.assertAlmostEqual(r["poisson_entropy_degeneracy_residual"],0.0)
        self.assertAlmostEqual(r["friction_energy_degeneracy_residual"],0.0)

    def test_energy_conserved_and_entropy_non_decreasing(self):
        r=canonical_demo()
        self.assertAlmostEqual(r["energy_rate"],0.0,places=12)
        self.assertGreaterEqual(r["entropy_rate"],-1e-12)
        self.assertAlmostEqual(r["entropy_rate"],1.0)

    def test_reversible_and_dissipative_sectors_both_nonzero(self):
        r=canonical_demo()
        self.assertGreater(sum(x*x for x in r["reversible_velocity"]),0)
        self.assertGreater(sum(x*x for x in r["dissipative_velocity"]),0)

    def test_rejects_non_antisymmetric_poisson_operator(self):
        with self.assertRaises(ValueError):
            generic_dynamics((1,0),(0,1),((0,1),(0,0)),((0,0),(0,1)))

    def test_rejects_non_symmetric_friction(self):
        with self.assertRaises(ValueError):
            generic_dynamics((1,0),(0,1),((0,1),(-1,0)),((1,1),(0,1)))

    def test_rejects_indefinite_friction(self):
        with self.assertRaises(ValueError):
            generic_dynamics((1,0),(0,1),((0,1),(-1,0)),((1,2),(2,1)))

    def test_rejects_degeneracy_violation(self):
        result=generic_dynamics((1,0),(0,1),((0,1),(-1,0)),((0,0),(0,1)))
        self.assertFalse(result["structure_valid"])
        self.assertGreater(result["poisson_entropy_degeneracy_residual"],0.0)


if __name__=="__main__":
    unittest.main()
