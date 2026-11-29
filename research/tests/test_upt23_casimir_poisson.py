"""UPT-23 tests for Casimir-dependent nonlinear cycle Poisson brackets."""
import unittest
from research.one_time_field.upt23_casimir_poisson import (
    casimir_scaled_bracket, jacobi_residual, nonlinear_graph_dynamics, run_study,
)


class UPT23CasimirPoissonTests(unittest.TestCase):
    def test_jacobi_identity_across_graph_sizes(self):
        for r in run_study():
            with self.subTest(n=r["n"]):
                self.assertLess(r["jacobi_residual"], 1e-10)

    def test_casimir_and_energy_constraint(self):
        for r in run_study():
            self.assertLess(r["casimir_residual"], 1e-10)
            self.assertLess(r["energy_constraint_residual"], 1e-10)

    def test_energy_conserved_and_entropy_produced(self):
        for r in run_study():
            self.assertAlmostEqual(r["energy_rate"], 0.0, places=9)
            self.assertGreater(r["entropy_rate"], 0.0)

    def test_both_sectors_active(self):
        for r in run_study():
            self.assertGreater(sum(x*x for x in r["reversible_velocity"]), 0.0)
            self.assertGreater(sum(x*x for x in r["dissipative_velocity"]), 0.0)

    def test_explicit_derivative_structure(self):
        z = (0.1, -0.2, 0.3, 0.4, -0.1)
        L, dL, ones, _ = casimir_scaled_bracket(z)
        self.assertLess(jacobi_residual(L, dL), 1e-12)
        for i in range(5):
            self.assertAlmostEqual(sum(L[i][j] for j in range(5)), 0.0, places=12)

    def test_rejects_invalid_state(self):
        with self.assertRaises(ValueError):
            casimir_scaled_bracket((1.0, 2.0))


if __name__ == "__main__":
    unittest.main()
