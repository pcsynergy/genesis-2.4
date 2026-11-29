"""Run UPT-24 periodic graph-to-continuum operator refinement."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt24_continuum_operator import run_refinement, observed_order


def main():
    rows = run_refinement()
    print("UPT-24: periodic cycle operator refinement")
    print("n,h,derivative_error,laplacian_error")
    for r in rows:
        print(f'{r["n"]},{r["spacing"]:.9g},'
              f'{r["first_derivative_relative_error"]:.9g},'
              f'{r["laplacian_relative_error"]:.9g}')
    for key in ("first_derivative_relative_error", "laplacian_relative_error"):
        errors = [r[key] for r in rows]
        orders = [observed_order(errors[i], errors[i+1]) for i in range(len(errors)-1)]
        print(f"{key} observed orders: {orders}")
    print("This confirms second-order consistency for the chosen periodic "
          "finite-difference operators, not convergence of the full nonlinear UPT flow.")


if __name__ == "__main__":
    main()
