"""UPT-41: 3+1-dimensional P-LOVE stress-energy and Einstein-source audit.

This is a matter-sector compatibility layer on prescribed Minkowski space.
It constructs the standard scalar-multiplet T_{mu nu} and its coupling
8*pi*G*T_{mu nu} as an Einstein-equation source. It does not solve for a
dynamical metric or claim a new gravitational theory.
"""
import math


def _validate(fields, weights):
    n = len(fields)
    if n < 2 or len(weights) != n:
        raise ValueError("at least two scalar fields and matching weights are required")
    if any(not math.isfinite(float(x)) for x in fields):
        raise ValueError("field values must be finite")
    for i, row in enumerate(weights):
        if len(row) != n:
            raise ValueError("weights must form a square matrix")
        for j, w in enumerate(row):
            if not math.isfinite(w) or w < 0:
                raise ValueError("weights must be finite and nonnegative")
            if abs(w - weights[j][i]) > 1e-12:
                raise ValueError("weights must be symmetric")
            if i == j and abs(w) > 1e-12:
                raise ValueError("self-couplings must vanish")


def _parameters(mass, coupling):
    if not math.isfinite(mass) or mass < 0:
        raise ValueError("mass must be finite and nonnegative")
    if not math.isfinite(coupling) or coupling < 0:
        raise ValueError("coupling must be finite and nonnegative")


def potential_energy(fields, weights, mass=0.4, coupling=0.3):
    _validate(fields, weights)
    _parameters(mass, coupling)
    n = len(fields)
    return (0.5 * mass**2 * sum(x*x for x in fields)
            + 0.5 * coupling * sum(
                weights[i][j] * (fields[i]-fields[j])**2
                for i in range(n) for j in range(i+1, n)))


def stress_energy_tensor_3plus1(fields, time_derivatives, spatial_gradients,
                                weights, mass=0.4, coupling=0.3):
    """Return covariant T_mu_nu (4x4) for signature (-,+,+,+)."""
    _validate(fields, weights)
    _parameters(mass, coupling)
    n = len(fields)
    if len(time_derivatives) != n or len(spatial_gradients) != n:
        raise ValueError("one time derivative and spatial gradient per field required")
    if any(len(g) != 3 for g in spatial_gradients):
        raise ValueError("each spatial gradient must have three components")
    values = tuple(time_derivatives) + tuple(x for g in spatial_gradients for x in g)
    if not all(math.isfinite(x) for x in values):
        raise ValueError("derivatives must be finite")
    u = potential_energy(fields, weights, mass, coupling)
    kinetic = 0.5 * sum(t*t + sum(x*x for x in grad)
                        for t, grad in zip(time_derivatives, spatial_gradients))
    tensor = [[0.0 for _ in range(4)] for _ in range(4)]
    tensor[0][0] = kinetic + u
    for a in range(3):
        tensor[0][a+1] = sum(time_derivatives[k] * spatial_gradients[k][a]
                             for k in range(n))
        tensor[a+1][0] = tensor[0][a+1]
        for b in range(3):
            tensor[a+1][b+1] = (
                sum(g[a]*g[b] for g in spatial_gradients)
                + (sum(t*t for t in time_derivatives) - kinetic - u
                   if a == b else 0.0)
            )
    return tuple(tuple(row) for row in tensor)


def einstein_source_tensor(fields, time_derivatives, spatial_gradients,
                           weights, newton_g=1.0, mass=0.4, coupling=0.3):
    """Return 8*pi*G*T_mu_nu; G is a model/unit parameter, not fitted data."""
    if not math.isfinite(newton_g) or newton_g < 0:
        raise ValueError("Newton coupling must be finite and nonnegative")
    tensor = stress_energy_tensor_3plus1(
        fields, time_derivatives, spatial_gradients, weights, mass, coupling)
    factor = 8.0 * math.pi * newton_g
    return tuple(tuple(factor*x for x in row) for row in tensor)


def field_equation_residuals(fields, box_values, weights,
                             mass=0.4, coupling=0.3):
    """R_A = Box(phi_A) - dU/dphi_A."""
    _validate(fields, weights)
    _parameters(mass, coupling)
    n = len(fields)
    if len(box_values) != n or not all(math.isfinite(x) for x in box_values):
        raise ValueError("one finite d'Alembertian per field is required")
    lap = [sum(weights[i]) * fields[i]
           - sum(weights[i][j]*fields[j] for j in range(n))
           for i in range(n)]
    return tuple(box_values[i] - mass**2*fields[i] - coupling*lap[i]
                 for i in range(n))


def flat_divergence_from_residuals(residuals, time_derivatives,
                                   spatial_gradients):
    """Return partial^mu T_mu_nu from field residuals in Minkowski space.

    For signature (-,+,+,+), component nu is sum_A R_A*partial_nu(phi_A).
    The returned four-vector is (time component, x, y, z).
    """
    n = len(residuals)
    if len(time_derivatives) != n or len(spatial_gradients) != n:
        raise ValueError("all field arrays must have equal length")
    if any(len(g) != 3 for g in spatial_gradients):
        raise ValueError("each spatial gradient must have three components")
    values = tuple(residuals) + tuple(time_derivatives) + tuple(
        x for g in spatial_gradients for x in g)
    if not all(math.isfinite(x) for x in values):
        raise ValueError("all values must be finite")
    return tuple(sum(residuals[k] * time_derivatives[k] for k in range(n))
                 if mu == 0 else
                 sum(residuals[k] * spatial_gradients[k][mu-1]
                     for k in range(n))
                 for mu in range(4))


def bianchi_consistency_residual(stress_divergence, newton_g=1.0):
    """Divergence of an Einstein source 8*pi*G*T, given div(T)."""
    if len(stress_divergence) != 4 or not all(
        math.isfinite(x) for x in stress_divergence
    ):
        raise ValueError("stress divergence must be a finite four-vector")
    if not math.isfinite(newton_g) or newton_g < 0:
        raise ValueError("Newton coupling must be finite and nonnegative")
    return tuple(8.0 * math.pi * newton_g * x for x in stress_divergence)
