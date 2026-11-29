"""Run UPT-18 graph-derived GENERIC operator experiment."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt18_graph_operators import graph_generic_dynamics


def main():
    r=graph_generic_dynamics()
    print("UPT-18: graph-derived reversible/dissipative operators")
    for key,value in r.items(): print(f"{key}: {value}")
    print("Interpretation: graph operators satisfy the declared degeneracy conditions; projections are explicit model assumptions, not derived microscopic physics.")

if __name__=="__main__": main()
