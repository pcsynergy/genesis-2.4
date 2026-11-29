"""Run the prescribed curved 2-D conformal geometry refinement experiment."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from research.one_time_field.curved_relational_geometry import curved_refinement_2d


def main():
    print("OTFT Experiment 3: curved 2-D conformal background")
    print("N,spacing,relative_operator_error,K_min,K_max,K_mean,energy")
    for row in curved_refinement_2d():
        print("{nodes_per_side},{spacing:.8g},{relative_operator_error:.8g},"
              "{curvature_min:.8g},{curvature_max:.8g},{curvature_mean:.8g},{energy:.10g}".format(**row))
    print("Prescribed conformal metric only; no dynamical geometry or physical validation.")


if __name__=="__main__":
    main()
