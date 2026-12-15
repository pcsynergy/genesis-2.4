from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt39_plove_covariant import (
    boost_gradient, lagrangian_density, euler_lagrange_residuals,
    energy_density,
)


def main():
    fields = (0.4, -0.2, 0.7)
    weights = ((0.0, 1.0, 0.5), (1.0, 0.0, 0.25), (0.5, 0.25, 0.0))
    gradients = ((0.3, -0.4), (-0.2, 0.6), (0.1, 0.25))
    v = 0.63
    boosted = tuple(boost_gradient(g, v) for g in gradients)
    L = lagrangian_density(fields, gradients, weights)
    L_boost = lagrangian_density(fields, boosted, weights)
    print("UPT-39 — Lorentz-Covariant P-LOVE Multiplet")
    print(f"Lagrangian density: {L:.12g}")
    print(f"Boosted density:    {L_boost:.12g}")
    print(f"Boost invariance residual: {L_boost-L:.12g}")
    print("Example field-equation residuals:",
          euler_lagrange_residuals(fields, (0.0,)*3, weights))
    print("Canonical energy density:",
          energy_density(fields, (0.2,-0.1,0.4), (0.3,0.2,-0.2), weights))
    print("Interpretation: conventional coupled scalar fields on fixed 1+1 Minkowski spacetime.")
    print("No dynamical gravity or empirical P-LOVE force is established.")


if __name__ == "__main__":
    main()
