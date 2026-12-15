from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt37_symmetry_breaking import audit_symmetry_breaking


def main():
    print("UPT-37 — Symmetry-Breaking Audit")
    for name, result in audit_symmetry_breaking().items():
        print(name)
        for key in ("energy_rate", "predicted_energy_rate",
                    "magnetization_squared_rate", "max_spin_norm_rate"):
            print(f"  {key}: {result[key]:.12g}")
    print("Static conservative dimensionless LLG models; no empirical data.")


if __name__ == "__main__":
    main()
