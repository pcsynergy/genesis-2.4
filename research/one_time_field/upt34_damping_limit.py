"""UPT-34: quantify full-LLG versus damping-only reduced vector fields."""
import math
from research.one_time_field.upt32_coupled_spin_llg import (
    effective_fields, initial_spins, norm, velocity,
)
from research.one_time_field.upt33_local_sphere_gradient import reduced_velocity


def compare_at_state(spins=None, alphas=(0.1, 0.5, 1.0, 2.0, 10.0, 100.0),
                     field_strength=1.0, exchange=0.2, gamma=1.0):
    spins = initial_spins() if spins is None else tuple(spins)
    fields = effective_fields(spins, field_strength, exchange)
    rows = []
    for alpha in alphas:
        full = velocity(spins, field_strength, exchange, gamma, alpha, True)
        damp = reduced_velocity(spins, field_strength, exchange, gamma, alpha)
        full_flat = tuple(x for row in full for x in row)
        damp_flat = tuple(x for row in damp for x in row)
        residual = tuple(a-b for a,b in zip(full_flat,damp_flat))
        full_norm, damp_norm, residual_norm = norm(full_flat), norm(damp_flat), norm(residual)
        rows.append({
            "alpha": alpha,
            "precession_to_damping_ratio": residual_norm/damp_norm if damp_norm else math.inf,
            "relative_residual_to_full": residual_norm/full_norm if full_norm else 0.0,
            "direction_error_rad": math.atan(1.0/alpha),
        })
    return {
        "rows": tuple(rows),
        "identity": "precession_norm / damping_norm = 1/alpha",
        "interpretation": (
            "The damping-only field becomes directionally close to full LLG "
            "as alpha increases, but this is an asymptotic approximation. "
            "The full equation and reduced equation have different trajectories "
            "at finite alpha."
        ),
        "physical_validation": False,
    }
