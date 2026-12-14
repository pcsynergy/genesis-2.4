"""UPT-31: structural compatibility audit against Landau-Lifshitz-Gilbert dynamics.

The audit uses a single unit magnetization vector in a prescribed effective
field. It tests invariants and separates precessional and dissipative terms.
It does not identify UPT's phenomenological node coordinates with measured
magnetization, nor does it claim a network-level physical realization.
"""
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def norm(a):
    return math.sqrt(dot(a, a))


def _validate_vector(v, name):
    if len(v) != 3 or not all(math.isfinite(x) for x in v):
        raise ValueError(f"{name} must contain three finite components")


def llg_terms(m, field, gamma=1.0, alpha=0.1):
    """Return normalized LLG precession, damping, and total velocity.

    Convention:
      dm/dt = -gamma/(1+alpha^2) *
              [m x H + alpha * m x (m x H)]
    Here m is a unit vector, H is a prescribed dimensionless effective field,
    gamma > 0, and alpha >= 0. Physical units require material-specific
    gyromagnetic ratio and field calibration.
    """
    _validate_vector(m, "m")
    _validate_vector(field, "field")
    if not math.isfinite(gamma) or gamma <= 0:
        raise ValueError("gamma must be finite and positive")
    if not math.isfinite(alpha) or alpha < 0:
        raise ValueError("alpha must be finite and nonnegative")
    if abs(norm(m) - 1.0) > 1e-8:
        raise ValueError("m must be a unit vector")

    mxh = cross(m, field)
    mxmxh = cross(m, mxh)
    scale = -gamma / (1.0 + alpha * alpha)
    precession = tuple(scale * x for x in mxh)
    damping = tuple(scale * alpha * x for x in mxmxh)
    velocity = tuple(a + b for a, b in zip(precession, damping))
    return {
        "precession": precession,
        "damping": damping,
        "velocity": velocity,
        "norm_rate": dot(m, velocity),
        "zeeman_energy_rate": -dot(field, velocity),
        "target_distance_rate": -dot(
            tuple(m[i] - field[i] / norm(field) for i in range(3)),
            velocity,
        ) if norm(field) > 0 else 0.0,
        "precession_norm": norm(precession),
        "damping_norm": norm(damping),
    }


def compatibility_audit(m=(0.6, 0.0, 0.8), field=(0.0, 0.0, 1.0),
                         alphas=(0.01, 0.1, 1.0, 10.0, 100.0)):
    """Quantify exact LLG properties and its mismatch with UPT-28 structure."""
    _validate_vector(m, "m")
    _validate_vector(field, "field")
    if abs(norm(m) - 1.0) > 1e-8:
        raise ValueError("m must be a unit vector")
    if norm(field) == 0:
        raise ValueError("field must be nonzero")

    rows = []
    for alpha in alphas:
        result = llg_terms(m, field, alpha=alpha)
        ratio = (result["precession_norm"] / result["damping_norm"]
                 if result["damping_norm"] > 0 else math.inf)
        rows.append({
            "alpha": alpha,
            "precession_to_damping_ratio": ratio,
            "norm_rate": result["norm_rate"],
            "zeeman_energy_rate": result["zeeman_energy_rate"],
            "target_distance_rate": result["target_distance_rate"],
        })

    return {
        "convention": "dimensionless LLG, prescribed constant effective field",
        "unit_magnetization": m,
        "effective_field": field,
        "rows": tuple(rows),
        "exact_properties": (
            "LLG preserves |m| for every alpha >= 0",
            "for alpha > 0, Zeeman energy -H dot m is nonincreasing",
            "precession is nonzero away from field alignment when alpha is finite",
        ),
        "upt28_comparison": {
            "shared_structure": (
                "a fixed-radius state constraint and target alignment can be "
                "compared at the level of invariants and monotone functionals"
            ),
            "mismatches": (
                "UPT-28 uses 2N phenomenological coordinates; a network of "
                "three-component spins has 3N components and local constraints",
                "UPT-28 uses a symmetric positive-semidefinite projected "
                "mobility; LLG contains a skew precessional contribution",
                "UPT-28 constrains one global quadratic norm; independent "
                "fixed-length spins conserve each local spin magnitude",
                "the LLG Lyapunov quantity is field-dependent Zeeman energy, "
                "not UPT-28's quadratic norm",
            ),
            "classification": "conditional_structural_analogy_not_equivalence",
        },
        "high_damping_limit": (
            "The precession/damping magnitude ratio is 1/alpha for a "
            "non-collinear state. Precession becomes relatively small as "
            "alpha grows, but the limit changes the effective timescale and "
            "does not by itself establish a UPT-28 network mapping."
        ),
        "physical_validation": False,
    }
