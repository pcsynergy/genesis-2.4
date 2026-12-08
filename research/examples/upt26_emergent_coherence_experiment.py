"""Run UPT-26 and print damage/reorganization diagnostics."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt26_emergent_coherence import compare_repair_scenarios


def main():
    comparison = compare_repair_scenarios()
    print("UPT-26: Emergent Coherence, Structural Damage, and Relational Recovery")
    for label, result in comparison.items():
        print("\nScenario:", label)
        for step, snapshot in result["snapshots"].items():
            print(
                f" step={step:4d} coherence={snapshot['coherence']:.6f}"
                f" mean_damage={snapshot['mean_damage']:.6f}"
                f" mismatch={snapshot['mean_edge_mismatch']:.6f}"
                f" min_conductance={snapshot['min_conductance']:.6f}"
            )
        print(" final coherence:", round(result["final_coherence"], 6))
        print(" final mean damage:", round(result["final_mean_damage"], 6))
    print("\nInterpretation: compare repair-enabled and repair-disabled trajectories.")
    print("This dimensionless phase-network model is not a material or spacetime theory.")


if __name__ == "__main__":
    main()
