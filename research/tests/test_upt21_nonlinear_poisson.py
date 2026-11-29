"""UPT-21 nonlinear Poisson and Onsager coupling tests."""
import unittest
from research.one_time_field.upt21_nonlinear_poisson import (
    nonlinear_dynamics, nonlinear_poisson, jacobi_residual,
)


class UPT21NonlinearPoissonTests(unittest.TestCase):
    def test_jacobi_identity_for_state_dependent_rank_two_bracket(self):
        for z in ((0.1, 0.2, -0.3), (1.0, -0.5, 0.7), (-1.2, 0.4, 0.2)):
            L, dL, _ = nonlinear_poisson(z)
            self.assertLess(jacobi_residual(L, dL), 1e-12)

    def test_bracket_remains_antisymmetric_and_has_casimir(self):
        L, _, _ = nonlinear_poisson((0.2, -0.1, 0.8))
        for i in range(3):
            for j in range(3):
                self.assertAlmostEqual(L[i][j]+L[j][i], 0.0, places=12)
        r = nonlinear_dynamics((0.2, -0.1, 0.8))
        self.assertLess(r["casimir_residual"], 1e-12)

    def test_nonlinear_coupled_dynamics_conserves_energy_and_produces_entropy(self):
        for z in ((0.1, 0.2, -0.3), (1.0, -0.5, 0.7), (-1.2, 0.4, 0.2)):
            with self.subTest(state=z):
                r = nonlinear_dynamics(z)
                self.assertAlmostEqual(r["energy_rate"], 0.0, places=10)
                self.assertGreater(r["entropy_rate"], 0.0)
                self.assertLess(r["energy_constraint_residual"], 1e-10)

    def test_both_sectors_are_active(self):
        r = nonlinear_dynamics((0.2, -0.1, 0.8))
        self.assertGreater(sum(x*x for x in r["reversible_velocity"]), 0)
        self.assertGreater(sum(x*x for x in r["dissipative_velocity"]), 0)

    def test_rejects_invalid_state(self):
        with self.assertRaises(ValueError):
            nonlinear_dynamics((1.0, 2.0))
        with self.assertRaises(ValueError):
            nonlinear_poisson((1.0, float("nan"), 2.0))


if __name__ == "__main__":
    unittest.main()
