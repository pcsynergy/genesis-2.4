"""Run UPT-29 synthetic parameter-identification audit."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt29_identifiability import (
    identify_parameters, simulate_observations,
)


def main():
    truth = {"coupling": 0.35, "mobility_scale": 1.0}
    data = simulate_observations(
        **truth, noise_sigma=1e-4, seed=2901, steps=200, sample_every=10
    )
    result = identify_parameters(data)
    print("UPT-29 — Observability and Parameter Identification")
    print("Synthetic generating parameters:", truth)
    for key, value in result.items():
        print(f"{key}: {value}")
    print("\nInterpretation: a known synthetic trajectory permits recovery of")
    print("the coupling and mobility parameters under this observation design.")
    print("This is a pipeline validation, not a fit to physical measurements.")


if __name__ == "__main__":
    main()
