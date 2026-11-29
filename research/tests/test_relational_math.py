import unittest
from research.one_time_field.relational_math import (
    graph_connected_components, multi_field_relational_energy,
    multi_field_relational_gradient, weighted_graph_laplacian,
)


class RelationalMathematicsTests(unittest.TestCase):
    def setUp(self):
        self.w = ((0.0, 1.0, 0.5), (1.0, 0.0, 2.0), (0.5, 2.0, 0.0))

    def test_laplacian_symmetric_zero_row_sum(self):
        lap = weighted_graph_laplacian(self.w)
        for i in range(3):
            self.assertAlmostEqual(sum(lap[i]), 0.0, places=14)
            for j in range(3):
                self.assertAlmostEqual(lap[i][j], lap[j][i], places=14)

    def test_energy_equals_edge_difference_form(self):
        x = (0.2, -0.4, 1.1)
        actual = multi_field_relational_energy((x,), self.w, ((1.0,),))
        expected = 0.5 * sum(self.w[i][j] * (x[i]-x[j])**2
                             for i in range(3) for j in range(i+1, 3))
        self.assertAlmostEqual(actual, expected, places=14)

    def test_uniform_common_mode_is_null(self):
        fields = ((3.0, 3.0, 3.0), (-2.0, -2.0, -2.0))
        c = ((1.0, 0.25), (0.25, 2.0))
        self.assertAlmostEqual(multi_field_relational_energy(fields, self.w, c), 0.0, places=14)
        for row in multi_field_relational_gradient(fields, self.w, c):
            for value in row:
                self.assertAlmostEqual(value, 0.0, places=14)

    def test_gradient_matches_centered_finite_difference(self):
        fields = ((0.2, -0.4, 1.1), (0.7, 0.1, -0.3))
        c = ((1.2, 0.3), (0.3, 0.8))
        grad = multi_field_relational_gradient(fields, self.w, c)
        eps = 1e-6
        for a in range(2):
            for i in range(3):
                plus, minus = [list(x) for x in fields], [list(x) for x in fields]
                plus[a][i] += eps
                minus[a][i] -= eps
                num = (multi_field_relational_energy(plus, self.w, c)
                       - multi_field_relational_energy(minus, self.w, c))/(2*eps)
                self.assertAlmostEqual(grad[a][i], num, places=8)

    def test_invariant_under_simultaneous_node_relabeling(self):
        fields = ((0.2, -0.4, 1.1), (0.7, 0.1, -0.3))
        c, p = ((1.2, 0.3), (0.3, 0.8)), (2, 0, 1)
        wp = tuple(tuple(self.w[i][j] for j in p) for i in p)
        fp = tuple(tuple(field[i] for i in p) for field in fields)
        self.assertAlmostEqual(multi_field_relational_energy(fields, self.w, c),
                               multi_field_relational_energy(fp, wp, c), places=14)

    def test_components(self):
        w = ((0.0,1.0,0.0,0.0),(1.0,0.0,0.0,0.0),
             (0.0,0.0,0.0,2.0),(0.0,0.0,2.0,0.0))
        self.assertEqual(graph_connected_components(w), ((0,1),(2,3)))
        self.assertEqual(graph_connected_components(self.w), ((0,1,2),))

    def test_invalid_graph_and_sector_matrix_rejected(self):
        with self.assertRaises(ValueError):
            weighted_graph_laplacian(((0.0,1.0),(0.0,0.0)))
        with self.assertRaises(ValueError):
            multi_field_relational_energy(((1.0,2.0),(2.0,3.0)),
                ((0.0,1.0),(1.0,0.0)), ((1.0,0.2),(0.1,1.0)))


if __name__ == "__main__":
    unittest.main()
