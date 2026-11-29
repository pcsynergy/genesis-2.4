"""Run UPT-21 nonlinear Poisson-bracket experiment."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt21_nonlinear_poisson import nonlinear_dynamics


def main():
    print("UPT-21: state-dependent Poisson bracket")
    print("z,bracket_scale,jacobi_residual,dE/dt,dS/dt")
    for z in ((0.1, 0.2, -0.3), (1.0, -0.5, 0.7), (-1.2, 0.4, 0.2)):
        r = nonlinear_dynamics(z)
        print(f'{z},{r["bracket_scale"]:.9g},{r["jacobi_residual"]:.3g},'
              f'{r["energy_rate"]:.3g},{r["entropy_rate"]:.9g}')
    print("The nonlinear bracket is Poisson in this three-dimensional rank-two "
          "construction; this does not establish a general higher-dimensional bracket.")


if __name__ == "__main__":
    main()
