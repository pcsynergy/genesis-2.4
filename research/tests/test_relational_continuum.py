import unittest
from research.one_time_field.relational_continuum import (
    continuum_relational_energy, continuum_relational_refinement,
    discrete_relational_operator, periodic_lattice, sampled_fourier_fields,
)
from research.one_time_field.relational_math import multi_field_relational_energy


class RelationalContinuumTests(unittest.TestCase):
    def setUp(self):
        self.length = 2.0 * 3.141592653589793
        self.amplitudes = (1.0, 0.6)
        self.coupling = ((1.0, 0.25), (0.25, 1.5))

    def test_periodic_lattice_has_expected_weights_and_degree(self):
        adjacency, dx = periodic_lattice(16, self.length)
        self.assertAlmostEqual(adjacency[0][1], 1.0/dx)
        self.assertAlmostEqual(adjacency[0][-1], 1.0/dx)
        self.assertEqual(sum(1 for w in adjacency[0] if w > 0), 2)

    def test_graph_energy_uses_correct_continuum_scaling(self):
        n = 64
        adjacency, _ = periodic_lattice(n, self.length)
        fields = sampled_fourier_fields(n, self.length, self.amplitudes)
        graph_energy = multi_field_relational_energy(fields, adjacency, self.coupling)
        exact = continuum_relational_energy(self.amplitudes, self.coupling, self.length)
        self.assertLess(abs(graph_energy-exact)/exact, 0.01)

    def test_discrete_operator_is_finite_and_correct_shape(self):
        fields = sampled_fourier_fields(32, self.length, self.amplitudes)
        result = discrete_relational_operator(fields, self.coupling, self.length)
        self.assertEqual(len(result), 2)
        self.assertEqual(len(result[0]), 32)
        self.assertTrue(all(abs(v) < 1e4 for row in result for v in row))

    def test_energy_gradient_matches_finite_difference(self):
        n = 16
        adjacency, _ = periodic_lattice(n, self.length)
        fields = [list(row) for row in sampled_fourier_fields(n, self.length, self.amplitudes)]
        eps = 1e-6
        a, i = 1, 3
        plus = [row[:] for row in fields]
        minus = [row[:] for row in fields]
        plus[a][i] += eps
        minus[a][i] -= eps
        e_plus = multi_field_relational_energy(plus, adjacency, self.coupling)
        e_minus = multi_field_relational_energy(minus, adjacency, self.coupling)
        numeric = (e_plus-e_minus)/(2*eps)
        operator = discrete_relational_operator(fields, self.coupling, self.length)
        # dE/dphi_ai = dx * strong-form operator_ai
        dx = self.length/n
        self.assertAlmostEqual(numeric, dx*operator[a][i], places=7)

    def test_energy_and_operator_errors_decrease_under_refinement(self):
        rows = continuum_relational_refinement(counts=(16, 32, 64, 128))
        energy_errors = [r["relative_energy_error"] for r in rows]
        operator_errors = [r["relative_operator_error"] for r in rows]
        self.assertTrue(all(x > y for x, y in zip(energy_errors, energy_errors[1:])), energy_errors)
        self.assertTrue(all(x > y for x, y in zip(operator_errors, operator_errors[1:])), operator_errors)
        self.assertGreater(energy_errors[1]/energy_errors[2], 3.5)
        self.assertGreater(operator_errors[1]/operator_errors[2], 3.5)

    def test_invalid_lattice_and_coupling_rejected(self):
        with self.assertRaises(ValueError):
            periodic_lattice(4, self.length)
        with self.assertRaises(ValueError):
            periodic_lattice(16, 0)
        with self.assertRaises(ValueError):
            continuum_relational_refinement(coupling=((1.0, 0.2), (0.1, 1.0)))


if __name__ == "__main__":
    unittest.main()
