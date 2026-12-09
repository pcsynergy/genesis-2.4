"""UPT-28 tests: coupled ring, global energy, and entropy production."""
import unittest
from research.one_time_field.upt28_coupled_network_recovery import (
    ring_species_mobility, simulate,
)


class UPT28CoupledNetworkRecoveryTests(unittest.TestCase):
    def test_global_energy_is_conserved(self):
        result = simulate()
        self.assertLess(result["relative_energy_drift"], 1e-9)
        for row in result["snapshots"].values():
            self.assertLess(abs(row["energy_rate"]), 1e-10)

    def test_entropy_production_is_nonnegative(self):
        result = simulate()
        self.assertGreater(result["final_entropy"], result["initial_entropy"])
        self.assertTrue(all(row["entropy_rate"] >= -1e-10
                            for row in result["snapshots"].values()))

    def test_collective_recovery_observables_move_in_expected_direction(self):
        result = simulate()
        self.assertLess(result["final_mean_damage"],
                        result["initial_mean_damage"])
        self.assertGreater(result["final_mean_recovered_coherence"],
                           result["initial_mean_recovered_coherence"])

    def test_graph_mobility_is_coupled_and_symmetric(self):
        gamma = ring_species_mobility(4, 0.35)
        self.assertTrue(any(abs(gamma[i][j]) > 1e-12
                            for i in range(8) for j in range(8) if i != j))
        self.assertTrue(all(abs(gamma[i][j]-gamma[j][i]) < 1e-12
                            for i in range(8) for j in range(8)))

    def test_coupling_changes_collective_velocity(self):
        self.assertGreater(simulate()["coupling_effect_norm"], 1e-6)

    def test_zero_coupling_recovers_diagonal_mobility(self):
        gamma = ring_species_mobility(4, 0.0)
        self.assertTrue(all(abs(gamma[i][j]-(1.0 if i == j else 0.0)) < 1e-12
                            for i in range(8) for j in range(8)))

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            simulate(node_count=2)
        with self.assertRaises(ValueError):
            simulate(coupling=-0.1)
        with self.assertRaises(ValueError):
            simulate(mobility_scale=0)


if __name__ == "__main__":
    unittest.main()
