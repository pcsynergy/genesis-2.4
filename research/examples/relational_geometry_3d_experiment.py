"""Run the 3-D prescribed conformal relational-geometry refinement study."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from research.one_time_field.relational_geometry_3d import refinement_3d


def main():
    print("OTFT Experiment 4: prescribed 3-D conformal geometry")
    print("N,spacing,relative_operator_error,R_min,R_max,energy")
    for row in refinement_3d():
        print("{nodes_per_side},{spacing:.8g},{relative_operator_error:.8g},"
              "{scalar_curvature_min:.8g},{scalar_curvature_max:.8g},{energy:.10g}".format(**row))
    print("Prescribed 3-D metric only; no dynamical geometry or physical validation.")


if __name__=="__main__":
    main()
