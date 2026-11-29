"""Run the OTFT multi-field relational graph-to-continuum experiment."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.relational_continuum import continuum_relational_refinement


def main():
    rows = continuum_relational_refinement()
    print("OTFT Relational Continuum Experiment 1")
    print("nodes,dx,graph_energy,continuum_energy,relative_energy_error,operator_rms_error,relative_operator_error")
    for row in rows:
        print("{nodes},{dx:.9g},{graph_energy:.12g},{continuum_energy:.12g},"
              "{relative_energy_error:.8g},{operator_rms_error:.8g},"
              "{relative_operator_error:.8g}".format(**row))
    print("Interpretation: convergence for a periodic uniform 1-D lattice and smooth Fourier modes; "
          "not a general graph-limit theorem or empirical validation.")


if __name__ == "__main__":
    main()
