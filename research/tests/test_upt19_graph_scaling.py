"""UPT-19 graph-size and topology study tests."""
import unittest
from research.one_time_field.upt19_graph_scaling import (
    graph_generic_dynamics, run_study,
)


class UPT19GraphScalingTests(unittest.TestCase):
    def test_all_cases_preserve_degeneracy_and_operator_symmetry(self):
        for r in run_study():
            with self.subTest(n=r["n"], topology=r["topology"]):
                self.assertLess(r["energy_degeneracy_residual"], 1e-10)
                self.assertLess(r["entropy_degeneracy_residual"], 1e-10)
                self.assertLess(r["poisson_antisymmetry_residual"], 1e-10)
                self.assertLess(r["friction_symmetry_residual"], 1e-10)
                self.assertGreaterEqual(r["friction_min_quadratic_basis"], -1e-10)

    def test_energy_conservation_and_positive_entropy_production(self):
        for r in run_study():
            with self.subTest(n=r["n"], topology=r["topology"]):
                self.assertAlmostEqual(r["energy_rate"], 0.0, places=9)
                self.assertGreater(r["entropy_rate"], 0.0)

    def test_both_sectors_active_for_selected_cases(self):
        for r in run_study():
            with self.subTest(n=r["n"], topology=r["topology"]):
                self.assertGreater(r["reversible_norm"], 1e-10)
                self.assertGreater(r["dissipative_norm"], 1e-10)

    def test_cycle_fourier_scaling_approaches_four_pi_squared(self):
        values = [graph_generic_dynamics(n, "cycle")["cycle_scaled_fourier_rayleigh"]
                  for n in (8, 16, 32, 64)]
        target = 4.0 * 3.141592653589793**2
        self.assertLess(abs(values[-1]-target), 0.04)
        self.assertLess(abs(values[-1]-target), abs(values[0]-target))

    def test_invalid_topology_rejected(self):
        with self.assertRaises(ValueError):
            graph_generic_dynamics(5, "star")


if __name__ == "__main__":
    unittest.main()
