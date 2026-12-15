from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt40_stress_energy import (
    stress_energy_tensor, field_equation_residuals,
    stress_energy_divergence_from_residuals,
)


def main():
    phi = (0.3, -0.4, 0.8)
    weights = ((0.0, 1.0, 0.5), (1.0, 0.0, 0.25), (0.5, 0.25, 0.0))
    dt, dx = (0.2, -0.1, 0.4), (-0.3, 0.5, 0.1)
    mass, coupling = 0.4, 0.7
    degree = [sum(row) for row in weights]
    lap_phi = [degree[i]*phi[i] - sum(weights[i][j]*phi[j] for j in range(3))
               for i in range(3)]
    boxes = tuple(mass**2*phi[i] + coupling*lap_phi[i] for i in range(3))
    residuals = field_equation_residuals(phi, boxes, weights, mass, coupling)
    tensor = stress_energy_tensor(phi, dt, dx, weights, mass, coupling)
    divergence = stress_energy_divergence_from_residuals(residuals, dt, dx)
    print("UPT-40 — P-LOVE stress-energy audit")
    print("T_mu_nu =", tensor)
    print("On-shell field residuals =", residuals)
    print("Stress-energy divergence =", divergence)
    print("Conclusion: conservation follows from the field equations on a fixed background.")
    print("This is standard scalar-field stress energy, not a derived gravitational theory.")


if __name__ == "__main__":
    main()
