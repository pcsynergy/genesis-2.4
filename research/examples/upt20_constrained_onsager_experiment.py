"""Run UPT-20 constrained Onsager graph derivation."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt20_constrained_onsager import derive_graph_dynamics


def main():
    print("UPT-20: constrained Onsager derivation")
    print("n,energy_rate,entropy_rate,energy_constraint,KKT_residual")
    for n in (3, 4, 5, 8, 12):
        r = derive_graph_dynamics(n)
        print(f'{n},{r["energy_rate"]:.12g},{r["entropy_rate"]:.12g},'
              f'{r["energy_constraint_residual"]:.3g},'
              f'{r["onsager_stationarity_residual"]:.3g}')
    print("The friction operator follows from constrained quadratic "
          "dissipation minimization; the reversible cycle operator remains "
          "a declared structural ansatz.")


if __name__ == "__main__":
    main()
