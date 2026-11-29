"""Run the flat 2-D OTFT relational geometry refinement experiment."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from research.one_time_field.relational_geometry_2d import refinement_2d


def main():
    rows=refinement_2d()
    print("OTFT Relational Geometry Experiment 2 — flat 2-D periodic lattice")
    print("N,spacing,graph_energy,continuum_energy,relative_energy_error,operator_rms_error,relative_operator_error")
    for r in rows:
        print("{nodes_per_side},{spacing:.9g},{graph_energy:.12g},{continuum_energy:.12g},"
              "{relative_energy_error:.8g},{operator_rms_error:.8g},"
              "{relative_operator_error:.8g}".format(**r))
    print("Regular flat 2-D lattice consistency only; no dynamical metric or physical validation.")


if __name__=="__main__":
    main()
