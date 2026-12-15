from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt32_coupled_spin_llg import initial_spins
from research.one_time_field.upt36_global_invariants import audit_global_invariants


def main():
    spins = initial_spins(5)
    print("UPT-36 — Coupling-Dependent Global Invariant Audit")
    for alpha in (0.0, 0.2, 0.8):
        result = audit_global_invariants(
            spins, field_strength=1.0, exchange=0.37, alpha=alpha)
        print(f"alpha={alpha:g}")
        for key in ("energy", "energy_rate", "energy_rate_identity",
                    "magnetization_squared", "magnetization_squared_rate",
                    "exchange_energy_rate"):
            print(f"  {key}: {result[key]:.12g}")
    print("Conventional dimensionless LLG identities; no physical data.")


if __name__ == "__main__":
    main()
