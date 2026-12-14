from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt33_local_sphere_gradient import local_constraint_audit


def main():
    r = local_constraint_audit(alpha=1.0)
    print("UPT-33 — Local-Sphere Dissipative Reduction")
    for key,value in r.items():
        print(f"{key}: {value}")
    print("This is the LLG damping component on a product of spheres,")
    print("not UPT-28's global quadratic constraint and not empirical validation.")


if __name__ == "__main__":
    main()
