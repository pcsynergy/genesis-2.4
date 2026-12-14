"""UPT-33: local-sphere constrained dissipative gradient reduction.

This is the damping-only component of LLG on a product of unit spheres.
It is not UPT-28's single-global-constraint model.
"""
from research.one_time_field.upt32_coupled_spin_llg import (
    effective_fields, energy, initial_spins, norm,
)


def local_tangent_projection(m, vector):
    """Project vector onto tangent plane at unit spin m."""
    if len(m) != 3 or len(vector) != 3:
        raise ValueError("m and vector must be three-vectors")
    m2 = sum(x*x for x in m)
    if abs(m2-1.0) > 1e-8:
        raise ValueError("m must be unit length")
    radial = sum(x*y for x,y in zip(m,vector))
    return tuple(v-radial*x for x,v in zip(m,vector))


def reduced_velocity(spins, field_strength=1.0, exchange=0.2,
                     gamma=1.0, alpha=1.0):
    """Return damping-only LLG vector field: c P_i H_i."""
    if gamma <= 0 or alpha < 0:
        raise ValueError("gamma must be positive and alpha nonnegative")
    fields = effective_fields(spins, field_strength, exchange)
    coefficient = gamma*alpha/(1.0+alpha*alpha)
    return tuple(tuple(coefficient*x for x in
                       local_tangent_projection(m,h))
                 for m,h in zip(spins,fields))


def local_constraint_audit(spins=None, field_strength=1.0, exchange=0.2,
                           gamma=1.0, alpha=1.0):
    spins = initial_spins() if spins is None else tuple(spins)
    fields = effective_fields(spins, field_strength, exchange)
    velocity = reduced_velocity(spins, field_strength, exchange, gamma, alpha)
    norm_rates = tuple(sum(a*b for a,b in zip(m,v))
                       for m,v in zip(spins,velocity))
    energy_rate = -sum(sum(h[k]*v[k] for k in range(3))
                       for h,v in zip(fields,velocity))
    return {
        "state_dimension": 3*len(spins),
        "constraint_count": len(spins),
        "max_abs_local_norm_rate": max(abs(x) for x in norm_rates),
        "energy_rate": energy_rate,
        "initial_energy": energy(spins,field_strength,exchange),
        "local_constraints": "one unit-sphere constraint per spin",
        "constraint_operator": "block-diagonal tangent projection",
        "not_upt28_global_constraint": True,
    }
