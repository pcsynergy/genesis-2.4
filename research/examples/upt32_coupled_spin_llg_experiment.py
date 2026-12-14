from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt32_coupled_spin_llg import simulate


def main():
    r = simulate()
    print("UPT-32 — Coupled Heisenberg Ring with LLG Dynamics")
    print("Parameters:", r["parameters"])
    for key in ("initial_energy", "final_energy", "max_energy_increase",
                "max_spin_norm_error"):
        print(f"{key}: {r[key]:.12g}")
    print("Interpretation: conventional dimensionless LLG baseline; no physical data.")


if __name__ == "__main__":
    main()
