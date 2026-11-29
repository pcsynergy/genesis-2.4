"""Run UPT-22 Jacobi stress test."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt22_jacobi_stress import run_stress_test


def main():
    print("UPT-22: naive state-dependent bracket Jacobi stress test")
    print("nodes,jacobi_residual,interpretation")
    for r in run_stress_test():
        status = "passes" if r["jacobi_residual"] < 1e-12 else "fails"
        print(f'{r["n"]},{r["jacobi_residual"]:.12g},{status}')
    print("A scalar multiplier with a generic state dependence is not a "
          "dimension-independent Poisson construction.")


if __name__ == "__main__":
    main()
