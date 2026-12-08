"""UPT-27 tests for energy-constrained Onsager recovery."""
import unittest
from research.one_time_field.upt27_energy_constrained_recovery import simulate


class UPT27EnergyConstrainedRecoveryTests(unittest.TestCase):
    def test_energy_is_conserved_to_numerical_tolerance(self):
        result = simulate()
        self.assertLess(result["max_relative_energy_drift"], 1e-9)
        for row in result["snapshots"].values():
            self.assertLess(row["max_abs_energy_rate"], 1e-10)

    def test_entropy_increases(self):
        result = simulate()
        self.assertGreater(
            result["final_mean_entropy"], result["initial_mean_entropy"]
        )
        self.assertTrue(all(
            row["min_entropy_rate"] >= -1e-10
            for row in result["snapshots"].values()
        ))

    def test_damage_falls_and_recovered_coherence_rises(self):
        result = simulate()
        self.assertLess(result["final_mean_damage"], result["initial_mean_damage"])
        self.assertGreater(
            result["final_mean_recovered_coherence"],
            result["initial_mean_recovered_coherence"],
        )

    def test_state_approaches_target(self):
        result = simulate()
        for state, target in zip(result["final_states"], result["targets"]):
            distance = sum((a-b)**2 for a,b in zip(state,target))**0.5
            self.assertLess(distance, 1e-4)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            simulate(edge_count=0)
        with self.assertRaises(ValueError):
            simulate(mobility_scale=0)


if __name__ == "__main__":
    unittest.main()
