"""Run OTFT/UPT dynamical-metric toy-model Experiments 5-10."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from research.one_time_field.dynamical_metric import (
    experiment_5_emergence, experiment_6_source_response,
    experiment_7_grid_refinement, experiment_8_initial_state_stability,
    experiment_9_fixed_vs_dynamic, experiment_10_parameter_sensitivity,
)


def main():
    print("Experiments 5-10: static Euclidean conformal metric toy model")
    for number,fn in ((5,experiment_5_emergence),(6,experiment_6_source_response),
                      (7,experiment_7_grid_refinement),(8,experiment_8_initial_state_stability),
                      (9,experiment_9_fixed_vs_dynamic),(10,experiment_10_parameter_sensitivity)):
        print(f"\nExperiment {number}")
        result=fn()
        if isinstance(result,list):
            for row in result: print(row)
        else: print(result)
    print("\nInterpretation: variational toy-model consistency only; not Lorentzian gravity or empirical validation.")


if __name__=="__main__":
    main()
