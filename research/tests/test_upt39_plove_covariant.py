import unittest
from research.one_time_field.upt39_plove_covariant import (
    boost_gradient, d_alembertian, lagrangian_density,
    euler_lagrange_residuals, energy_density, relational_laplacian,
)


class UPT39PLoveCovariantTests(unittest.TestCase):
    def setUp(self):
        self.fields = (0.4, -0.2, 0.7)
        self.weights = ((0.0, 1.0, 0.5),
                        (1.0, 0.0, 0.25),
                        (0.5, 0.25, 0.0))
        self.gradients = ((0.3, -0.4), (-0.2, 0.6), (0.1, 0.25))

    def test_lagrangian_density_is_lorentz_invariant_under_boost(self):
        v = 0.63
        boosted = tuple(boost_gradient(g, v) for g in self.gradients)
        before = lagrangian_density(self.fields, self.gradients, self.weights)
        after = lagrangian_density(self.fields, boosted, self.weights)
        self.assertAlmostEqual(before, after, places=12)

    def test_d_alembertian_is_boost_invariant(self):
        dtt, dxx, dtx, v = 0.7, -0.2, 0.13, 0.51
        gamma = 1.0 / (1.0-v*v)**0.5
        dtt_p = gamma**2*(dtt+2*v*dtx+v*v*dxx)
        dxx_p = gamma**2*(v*v*dtt+2*v*dtx+dxx)
        self.assertAlmostEqual(d_alembertian((dtt, dxx)),
                               d_alembertian((dtt_p, dxx_p)), places=12)

    def test_collective_uniform_mode_has_no_relational_force(self):
        fields = (0.8, 0.8, 0.8)
        residuals = euler_lagrange_residuals(fields, (0.0,)*3, self.weights,
                                              mass=0.0, coupling=1.7)
        for value in residuals:
            self.assertAlmostEqual(value, 0.0, places=14)

    def test_relative_mode_restoring_term_matches_graph_laplacian(self):
        fields = (1.0, -1.0, 0.0)
        lap = relational_laplacian(self.weights)
        residuals = euler_lagrange_residuals(fields, (0.0,)*3, self.weights,
                                              mass=0.0, coupling=1.0)
        expected = tuple(-sum(lap[i][j]*fields[j] for j in range(3))
                         for i in range(3))
        for actual, target in zip(residuals, expected):
            self.assertAlmostEqual(actual, target, places=12)

    def test_energy_density_nonnegative_for_nonnegative_parameters(self):
        value = energy_density(self.fields, (0.2, -0.1, 0.4),
                               (0.3, 0.2, -0.2), self.weights)
        self.assertGreaterEqual(value, 0.0)

    def test_zero_relational_coupling_decouples_components(self):
        a = euler_lagrange_residuals(self.fields, (0.0,)*3, self.weights,
                                     mass=0.4, coupling=0.0)
        for actual, expected in zip(a, tuple(-0.4**2*x for x in self.fields)):
            self.assertAlmostEqual(actual, expected, places=14)

    def test_invalid_non_symmetric_weights_rejected(self):
        bad = ((0.0, 1.0), (0.0, 0.0))
        with self.assertRaises(ValueError):
            lagrangian_density((0.1, 0.2), ((0.0, 0.0),)*2, bad)

    def test_sub_luminal_boost_required(self):
        with self.assertRaises(ValueError):
            boost_gradient((1.0, 0.0), 1.0)


if __name__ == "__main__":
    unittest.main()
