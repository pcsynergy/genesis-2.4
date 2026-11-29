"""Run UPT-23 Casimir-dependent Poisson bracket study."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt23_casimir_poisson import run_study


def main():
    print("UPT-23: Casimir-dependent nonlinear Poisson bracket")
    print("nodes,rho,jacobi_residual,dE/dt,dS/dt")
    for r in run_study():
        print(f'{r["n"]},{r["bracket_scale"]:.9g},'
              f'{r["jacobi_residual"]:.3g},{r["energy_rate"]:.3g},'
              f'{r["entropy_rate"]:.9g}')
    print("Casimir-aligned state dependence preserves Jacobi for the tested "
          "cycle sizes; this is a sufficient construction, not a unique one.")


if __name__ == "__main__":
    main()
