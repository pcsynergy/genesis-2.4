"""UPT-40: stress-energy tensor and conservation identity for P-LOVE scalars.

The module evaluates the standard Hilbert stress tensor for a multiplet
on 1+1 Minkowski space (the same matter expression extends covariantly
to a prescribed curved metric). It does not solve gravitational dynamics.
"""
import math


def _validate(fields, weights):
    n = len(fields)
    if n < 2 or len(weights) != n:
        raise ValueError("at least two fields and a matching weight matrix are required")
    if any(not math.isfinite(float(x)) for x in fields):
        raise ValueError("fields must be finite")
    for i, row in enumerate(weights):
        if len(row) != n:
            raise ValueError("weights must be square")
        for j, w in enumerate(row):
            if not math.isfinite(w) or w < 0:
                raise ValueError("weights must be finite and nonnegative")
            if abs(w - weights[j][i]) > 1e-12:
                raise ValueError("weights must be symmetric")
            if i == j and abs(w) > 1e-12:
                raise ValueError("diagonal weights must vanish")


def _params(mass, coupling):
    if not math.isfinite(mass) or mass < 0:
        raise ValueError("mass must be finite and nonnegative")
    if not math.isfinite(coupling) or coupling < 0:
        raise ValueError("coupling must be finite and nonnegative")


def potential_energy(fields, weights, mass=0.4, coupling=0.3):
    _validate(fields, weights)
    _params(mass, coupling)
    n = len(fields)
    return (0.5 * mass**2 * sum(x*x for x in fields)
            + 0.5 * coupling * sum(
                weights[i][j] * (fields[i]-fields[j])**2
                for i in range(n) for j in range(i+1, n)))


def stress_energy_tensor(fields, time_derivatives, space_derivatives, weights,
                         mass=0.4, coupling=0.3):
    """Return covariant components (T_00, T_01, T_11) in metric (-,+)."""
    _validate(fields, weights)
    _params(mass, coupling)
    n = len(fields)
    arrays = (time_derivatives, space_derivatives)
    if any(len(a) != n for a in arrays):
        raise ValueError("derivative arrays must match fields")
    if not all(math.isfinite(x) for a in arrays for x in a):
        raise ValueError("derivatives must be finite")
    u = potential_energy(fields, weights, mass, coupling)
    kinetic_sum = sum(t*t + x*x for t, x in zip(time_derivatives, space_derivatives))
    t00 = 0.5 * kinetic_sum + u
    t01 = sum(t*x for t, x in zip(time_derivatives, space_derivatives))
    t11 = 0.5 * kinetic_sum - u
    return ((t00, t01), (t01, t11))


def field_equation_residuals(fields, box_values, weights,
                             mass=0.4, coupling=0.3):
    """R_A = Box(phi_A) - dU/dphi_A."""
    _validate(fields, weights)
    _params(mass, coupling)
    n = len(fields)
    if len(box_values) != n or not all(math.isfinite(x) for x in box_values):
        raise ValueError("one finite d'Alembertian value per field is required")
    degree = [sum(weights[i]) for i in range(n)]
    lap_phi = [degree[i]*fields[i] - sum(weights[i][j]*fields[j] for j in range(n))
               for i in range(n)]
    return tuple(box_values[i] - mass**2*fields[i] - coupling*lap_phi[i]
                 for i in range(n))


def stress_energy_divergence_from_residuals(residuals, time_derivatives,
                                             space_derivatives):
    """Return (partial^mu T_mu0, partial^mu T_mu1) from field residuals.

    With signature (-,+), this equals -sum_A R_A partial_nu phi_A
    for the covariant divergence partial^mu T_mu_nu.
    """
    n = len(residuals)
    if len(time_derivatives) != n or len(space_derivatives) != n:
        raise ValueError("all arrays must have equal length")
    vals = tuple(residuals) + tuple(time_derivatives) + tuple(space_derivatives)
    if not all(math.isfinite(x) for x in vals):
        raise ValueError("all values must be finite")
    return (-sum(r*t for r, t in zip(residuals, time_derivatives)),
            -sum(r*x for r, x in zip(residuals, space_derivatives)))
