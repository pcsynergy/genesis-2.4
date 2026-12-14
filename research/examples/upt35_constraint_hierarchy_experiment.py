from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt35_constraint_hierarchy import audit_constraint_hierarchy


def main():
    r=audit_constraint_hierarchy()
    print("UPT-35 — Local/Global Constraint Hierarchy")
    for key,value in r.items():
        print(f"{key}: {value}")
    print("\nConclusion: local fixed-radius constraints imply one global norm,")
    print("but a global norm alone permits inter-block radial transfer.")
    print("This is an exact geometric result, not empirical validation.")


if __name__ == "__main__":
    main()
