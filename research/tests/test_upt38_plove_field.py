import unittest
from research.one_time_field.upt38_plove_field import (
    ring_relations, shared_field, relational_potential, velocity,
    potential_rate, simulate,
)


class UPT38PLoveFieldTests(unittest.TestCase):
    def setUp(self):
        self.states = ((1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0))
        self.weights = ring_relations(4, 0.5)

    def test_shared_field_is_conserved_by_relational_flow(self):
        result = simulate(self.states, self.weights, mobility=0.4, dt=0.01, steps=500)
        self.assertLess(result["shared_field_drift"], 1e-12)

    def test_relational_potential_is_nonincreasing(self):
        result = simulate(self.states, self.weights, mobility=0.4, dt=0.01, steps=500)
        self.assertLess(result["final_relational_potential"],
                        result["initial_relational_potential"])
        self.assertLessEqual(result["potential_change"], 0.0)

    def test_exact_continuous_dissipation_identity_is_nonpositive(self):
        self.assertLess(potential_rate(self.states, self.weights, 0.7), 0.0)

    def test_uniform_state_is_stationary(self):
        states = ((0.3, -0.2),) * 4
        self.assertEqual(velocity(states, self.weights), ((0.0, 0.0),) * 4)
        self.assertAlmostEqual(relational_potential(states, self.weights), 0.0)

    def test_disconnected_graph_preserves_each_component_mean(self):
        weights = ((0.0, 1.0, 0.0, 0.0),
                   (1.0, 0.0, 0.0, 0.0),
                   (0.0, 0.0, 0.0, 2.0),
                   (0.0, 0.0, 2.0, 0.0))
        states = ((1.0, 0.0), (0.0, 0.0), (0.0, 1.0), (0.0, -1.0))
        result = simulate(states, weights, mobility=0.2, dt=0.01, steps=500)
        before = ((0.5, 0.0), (0.0, 0.0))
        after = ((result["final_state"][0][0] + result["final_state"][1][0]) / 2,
                 (result["final_state"][0][1] + result["final_state"][1][1]) / 2)
        self.assertAlmostEqual(before[0][0], after[0], places=12)
        self.assertAlmostEqual(before[0][1], after[1], places=12)
        self.assertAlmostEqual(before[1][0],
            (result["final_state"][2][0] + result["final_state"][3][0]) / 2, places=12)
        self.assertAlmostEqual(before[1][1],
            (result["final_state"][2][1] + result["final_state"][3][1]) / 2, places=12)

    def test_invalid_asymmetric_or_negative_weights_rejected(self):
        with self.assertRaises(ValueError):
            relational_potential(self.states, ((0, 1, 0, 0), (0, 0, 0, 0),
                                               (0, 0, 0, 0), (0, 0, 0, 0)))
        with self.assertRaises(ValueError):
            relational_potential(self.states, ((0, -1, 0, 0), (-1, 0, 0, 0),
                                               (0, 0, 0, 0), (0, 0, 0, 0)))

    def test_stability_guard_rejects_large_step(self):
        with self.assertRaises(ValueError):
            simulate(self.states, self.weights, mobility=1.0, dt=1.0, steps=1)


if __name__ == "__main__":
    unittest.main()
