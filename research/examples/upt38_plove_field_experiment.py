from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt38_plove_field import ring_relations, simulate


def main():
    states = ((1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0))
    result = simulate(states, ring_relations(4, 0.5),
                      mobility=0.4, dt=0.01, steps=500)
    print("UPT-38 — P-LOVE Relational-Potential Field Prototype")
    print("P: two-component node potential states")
    print("LOVE: symmetric nonnegative relational coupling weights")
    print("FIELD: shared graph system and conserved mean mode")
    for key in ("initial_shared_field", "final_shared_field",
                "initial_relational_potential", "final_relational_potential",
                "shared_field_drift", "potential_change",
                "initial_potential_rate"):
        print(f"{key}: {result[key]}")
    print(result["scope"])
    print("Interpretation: graph diffusion/consensus, not a measured love force.")


if __name__ == "__main__":
    main()
