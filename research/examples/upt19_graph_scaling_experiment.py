"""Run UPT-19 graph-size and topology study."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt19_graph_scaling import run_study


def main():
    print("UPT-19: graph-size and topology study")
    print("n,topology,edges,|L e|,|M s|,dE/dt,dS/dt,n^2*lambda1_proxy")
    for r in run_study():
        print(f'{r["n"]},{r["topology"]},{r["edge_count"]},'
              f'{r["reversible_norm"]:.9g},{r["dissipative_norm"]:.9g},'
              f'{r["energy_rate"]:.3g},{r["entropy_rate"]:.9g},'
              f'{r["cycle_scaled_fourier_rayleigh"]}')
    print("Interpretation: algebraic constraints persist in these finite cases. "
          "Topology changes activity magnitudes; cycle Fourier scaling is a "
          "continuum-inspired diagnostic, not a proof of continuum convergence.")


if __name__ == "__main__":
    main()
