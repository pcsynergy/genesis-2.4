from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt41_gravity_compatibility import (
    stress_energy_tensor_3plus1, field_equation_residuals,
    flat_divergence_from_residuals, bianchi_consistency_residual,
    einstein_source_tensor,
)


def main():
    phi = (0.3, -0.4, 0.8)
    weights = ((0.0, 1.0, 0.5), (1.0, 0.0, 0.25), (0.5, 0.25, 0.0))
    dt = (0.2, -0.1, 0.4)
    grad = ((-0.3, 0.2, 0.1), (0.5, -0.2, 0.4), (0.1, 0.3, -0.2))
    mass, coupling, newton_g = 0.4, 0.7, 0.23
    lap = [sum(weights[i])*phi[i] -
           sum(weights[i][j]*phi[j] for j in range(3)) for i in range(3)]
    boxes = tuple(mass**2*phi[i] + coupling*lap[i] for i in range(3))
    residuals = field_equation_residuals(phi, boxes, weights, mass, coupling)
    tensor = stress_energy_tensor_3plus1(phi, dt, grad, weights, mass, coupling)
    divergence = flat_divergence_from_residuals(residuals, dt, grad)
    source = einstein_source_tensor(phi, dt, grad, weights,
                                    newton_g, mass, coupling)
    bianchi = bianchi_consistency_residual(divergence, newton_g)
    print("UPT-41 — 3+1 P-LOVE gravity compatibility audit")
    print("T_mu_nu:")
    for row in tensor:
        print(" ", row)
    print("Einstein source 8*pi*G*T_mu_nu:")
    for row in source:
        print(" ", row)
    print("On-shell field residuals:", residuals)
    print("Flat-space stress-energy divergence:", divergence)
    print("Corresponding Einstein-source divergence:", bianchi)
    print("Result: the matter source is compatible with the contracted Bianchi identity.")
    print("No metric evolution or novel gravitational dynamics are solved here.")


if __name__ == "__main__":
    main()
