"""Execute UPT-28 coupled-ring recovery experiment."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt28_coupled_network_recovery import simulate


def main():
    r = simulate()
    print("UPT-28 — Globally Constrained Coupled-Network Recovery")
    print("Parameters:", r["parameters"])
    for key in ("initial_energy", "final_energy", "relative_energy_drift",
                "initial_entropy", "final_entropy",
                "initial_mean_damage", "final_mean_damage",
                "initial_mean_recovered_coherence",
                "final_mean_recovered_coherence", "coupling_effect_norm"):
        print(f"{key}: {r[key]:.12g}")
    print("\nSnapshots:")
    for step, row in r["snapshots"].items():
        print(f"step={step:4d} E={row['energy']:.12f} "
              f"S={row['entropy']:.9f} "
              f"dE/dt={row['energy_rate']:.3e} "
              f"dS/dt={row['entropy_rate']:.3e} "
              f"mean_d={row['mean_damage']:.6f} "
              f"mean_c={row['mean_recovered_coherence']:.6f}")
    print("\nInterpretation: off-diagonal graph mobility changes the collective")
    print("velocity while one global quadratic energy constraint is preserved.")
    print("Dimensionless phenomenological model; not empirical validation.")


if __name__ == "__main__":
    main()
