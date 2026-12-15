import unittest
from research.one_time_field.upt40_stress_energy import (
    potential_energy, stress_energy_tensor, field_equation_residuals,
    stress_energy_divergence_from_residuals,
)


class UPT40StressEnergyTests(unittest.TestCase):
    def setUp(self):
        self.phi = (0.3, -0.4, 0.8)
        self.weights = ((0.0, 1.0, 0.5), (1.0, 0.0, 0.25), (0.5, 0.25, 0.0))
        self.dt = (0.2, -0.1, 0.4)
        self.dx = (-0.3, 0.5, 0.1)

    def test_potential_is_nonnegative(self):
        self.assertGreaterEqual(potential_energy(self.phi, self.weights), 0.0)

    def test_tensor_is_symmetric(self):
        t = stress_energy_tensor(self.phi, self.dt, self.dx, self.weights)
        self.assertEqual(t[0][1], t[1][0])

    def test_energy_density_matches_positive_hamiltonian(self):
        t = stress_energy_tensor(self.phi, self.dt, self.dx, self.weights)
        expected = 0.5*sum(x*x for x in self.dt+self.dx) + potential_energy(self.phi, self.weights)
        self.assertAlmostEqual(t[0][0], expected, places=14)
        self.assertGreaterEqual(t[0][0], 0.0)

    def test_spatial_stress_component(self):
        t = stress_energy_tensor(self.phi, self.dt, self.dx, self.weights)
        expected = 0.5*sum(x*x for x in self.dt+self.dx) - potential_energy(self.phi, self.weights)
        self.assertAlmostEqual(t[1][1], expected, places=14)

    def test_on_shell_stress_energy_divergence_vanishes(self):
        # Choose Box(phi) = dU/dphi, so all Euler-Lagrange residuals vanish.
        mass, coupling = 0.4, 0.7
        n = len(self.phi)
        degree = [sum(row) for row in self.weights]
        lap_phi = [degree[i]*self.phi[i] - sum(self.weights[i][j]*self.phi[j] for j in range(n))
                   for i in range(n)]
        boxes = tuple(mass**2*self.phi[i] + coupling*lap_phi[i] for i in range(n))
        residuals = field_equation_residuals(self.phi, boxes, self.weights, mass, coupling)
        div = stress_energy_divergence_from_residuals(residuals, self.dt, self.dx)
        for value in div:
            self.assertAlmostEqual(value, 0.0, places=14)

    def test_off_shell_divergence_identity(self):
        boxes = (0.7, -0.2, 0.1)
        residuals = field_equation_residuals(self.phi, boxes, self.weights)
        div = stress_energy_divergence_from_residuals(residuals, self.dt, self.dx)
        expected = (-sum(r*t for r, t in zip(residuals, self.dt)),
                    -sum(r*x for r, x in zip(residuals, self.dx)))
        for a, b in zip(div, expected):
            self.assertAlmostEqual(a, b, places=14)

    def test_rejects_asymmetric_graph(self):
        with self.assertRaises(ValueError):
            stress_energy_tensor((0.1, 0.2), (0.0, 0.0), (0.0, 0.0),
                                 ((0.0, 1.0), (0.0, 0.0)))


if __name__ == "__main__":
    unittest.main()
