"""UPT-26 tests: emergent coherence, relational stress proxy, and repair."""
import unittest
from research.one_time_field.upt26_emergent_coherence import (
    coherence, simulate, compare_repair_scenarios,
)


class UPT26EmergentCoherenceTests(unittest.TestCase):
    def test_coherence_bounds_and_synchronized_state(self):
        self.assertAlmostEqual(coherence([0.0, 0.0, 0.0]), 1.0)
        self.assertGreaterEqual(coherence([0.0, 1.0, 2.0]), 0.0)
        self.assertLessEqual(coherence([0.0, 1.0, 2.0]), 1.0)

    def test_damage_is_bounded_and_snapshots_are_present(self):
        result = simulate()
        self.assertTrue(all(0.0 <= d <= 1.0 for d in result["final_damage"]))
        self.assertEqual(len(result["snapshots"]), 3)
        self.assertGreater(result["snapshots"][1000]["mean_damage"], 0.0)

    def test_repair_reduces_damage_relative_to_no_repair(self):
        comparison = compare_repair_scenarios()
        repaired = comparison["with_repair"]["final_mean_damage"]
        unrepaired = comparison["without_repair"]["final_mean_damage"]
        self.assertLess(repaired, unrepaired)

    def test_repair_scenario_reports_coherence(self):
        comparison = compare_repair_scenarios()
        for result in comparison.values():
            self.assertGreaterEqual(result["final_coherence"], 0.0)
            self.assertLessEqual(result["final_coherence"], 1.0)

    def test_invalid_network_rejected(self):
        with self.assertRaises(ValueError):
            simulate(node_count=5)


if __name__ == "__main__":
    unittest.main()
