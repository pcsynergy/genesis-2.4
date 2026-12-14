"""Run the UPT-31 Landau-Lifshitz-Gilbert compatibility audit."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from research.one_time_field.upt31_llg_compatibility import compatibility_audit


def main():
    audit = compatibility_audit()
    print("UPT-31 — LLG Structural Compatibility Audit")
    print("Convention:", audit["convention"])
    print("Initial unit magnetization:", audit["unit_magnetization"])
    print("Prescribed effective field:", audit["effective_field"])
    print("\nDamping sweep:")
    for row in audit["rows"]:
        print(
            f"alpha={row['alpha']:8.3g} "
            f"precession/damping={row['precession_to_damping_ratio']:10.5g} "
            f"d|m|^2/2dt={row['norm_rate']:+.3e} "
            f"dE_Z/dt={row['zeeman_energy_rate']:+.6e} "
            f"d(target distance)/dt={row['target_distance_rate']:+.6e}"
        )
    print("\nUPT-28 comparison:")
    print("Classification:", audit["upt28_comparison"]["classification"])
    for mismatch in audit["upt28_comparison"]["mismatches"]:
        print("-", mismatch)
    print("\nConclusion: conditional structural analogy, not equivalence.")
    print("No physical data were acquired; no empirical validation is claimed.")


if __name__ == "__main__":
    main()
