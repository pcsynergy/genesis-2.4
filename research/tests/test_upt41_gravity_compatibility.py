import math
import unittest
from research.one_time_field.upt41_gravity_compatibility import (
    stress_energy_tensor_3plus1, einstein_source_tensor,
    field_equation_residuals, flat_divergence_from_residuals,
    bianchi_consistency_residual, potential_energy,
)


class UPT41GravityCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.phi = (0.3, -0.4, 0.8)
        self.weights = ((0.0, 1.0, 0.5),
                        (1.0, 0.0, 0.25),
                        (0.5, 0.25, 0.0))
        self.dt = (0.2, -0.1, 0.4)
        self.grad = ((-0.3, 0.2, 0.1),
                     (0.5, -0.2, 0.4),
                     (0.1, 0.3, -0.2))

    def test_tensor_is_symmetric(self):
        t = stress_energy_tensor_3plus1(self.phi, self.dt, self.grad, self.weights)
        for i in range(4):
            for j in range(4):
                self.assertAlmostEqual(t[i][j], t[j][i], places=14)

    def test_energy_density_is_nonnegative(self):
        t = stress_energy_tensor_3plus1(self.phi, self.dt, self.grad, self.weights)
        expected = (0.5 * sum(x*x for x in self.dt)
                    + 0.5 * sum(x*x for g in self.grad for x in g)
                    + potential_energy(self.phi, self.weights))
        self.assertAlmostEqual(t[0][0], expected, places=14)
        self.assertGreaterEqual(t[0][0], 0.0)

    def test_spatial_stress_components(self):
        t = stress_energy_tensor_3plus1(self.phi, self.dt, self.grad, self.weights)
        u = potential_energy(self.phi, self.weights)
        for i in range(3):
            for j in range(3):
                expected = sum(g[i]*g[j] for g in self.grad)
                if i == j:
                    expected += 0.5*sum(x*x for x in self.dt)
                    expected -= 0.5*sum(x*x for g in self.grad for x in g) + u
                self.assertAlmostEqual(t[i+1][j+1], expected, places=14)

    def test_einstein_source_is_scaled_stress_tensor(self):
        g = 0.17
        t = stress_energy_tensor_3plus1(self.phi, self.dt, self.grad, self.weights)
        source = einstein_source_tensor(self.phi, self.dt, self.grad,
                                         self.weights, newton_g=g)
        for i in range(4):
            for j in range(4):
                self.assertAlmostEqual(source[i][j], 8*math.pi*g*t[i][j], places=13)

    def test_on_shell_divergence_and_bianchi_source_vanish(self):
        mass, coupling, newton_g = 0.4, 0.7, 0.23
        n = len(self.phi)
        lap = [sum(self.weights[i]) * self.phi[i]
               - sum(self.weights[i][j]*self.phi[j] for j in range(n))
               for i in range(n)]
        boxes = tuple(mass**2*self.phi[i] + coupling*lap[i] for i in range(n))
        residuals = field_equation_residuals(self.phi, boxes, self.weights,
                                             mass, coupling)
        div = flat_divergence_from_residuals(residuals, self.dt, self.grad)
        bianchi = bianchi_consistency_residual(div, newton_g)
        for value in div + bianchi:
            self.assertAlmostEqual(value, 0.0, places=14)

    def test_off_shell_divergence_identity(self):
        boxes = (0.7, -0.2, 0.1)
        residuals = field_equation_residuals(self.phi, boxes, self.weights)
        div = flat_divergence_from_residuals(residuals, self.dt, self.grad)
        expected = tuple(
            sum(residuals[k] * (self.dt[k] if mu == 0 else self.grad[k][mu-1])
                for k in range(len(self.phi)))
            for mu in range(4))
        for a, b in zip(div, expected):
            self.assertAlmostEqual(a, b, places=14)

    def test_invalid_gradient_dimension_rejected(self):
        with self.assertRaises(ValueError):
            stress_energy_tensor_3plus1(self.phi, self.dt,
                                        ((0.0, 0.0),)*3, self.weights)

    def test_negative_newton_coupling_rejected(self):
        with self.assertRaises(ValueError):
            einstein_source_tensor(self.phi, self.dt, self.grad,
                                   self.weights, newton_g=-1.0)


if __name__ == "__main__":
    unittest.main()
