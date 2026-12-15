"""UPT-39: Lorentz-covariant P-LOVE multiplet with internal relational coupling.

A finite set of real scalar fields lives on 1+1 Minkowski spacetime.
P is the multiplet of potential fields; LOVE is a symmetric weighted
coupling graph between field components; FIELD is the common spacetime
background and the graph's collective zero mode.

This is a conventional classical multi-scalar field theory on fixed flat
spacetime. It is not a claim that love is a new fundamental force.
"""
import math


def _validate(fields, weights):
    n = len(fields)
    if n < 2 or len(weights) != n:
        raise ValueError("at least two scalar fields and a matching weight matrix are required")
    if any(not math.isfinite(float(x)) for x in fields):
        raise ValueError("field values must be finite")
    for i, row in enumerate(weights):
        if len(row) != n:
            raise ValueError("relational weights must form a square matrix")
        for j, value in enumerate(row):
            if not math.isfinite(value) or value < 0:
                raise ValueError("relational weights must be finite and nonnegative")
            if abs(value - weights[j][i]) > 1e-12:
                raise ValueError("relational weights must be symmetric")
            if i == j and abs(value) > 1e-12:
                raise ValueError("self-coupling weights must be zero")


def _parameters(mass, coupling):
    if not math.isfinite(mass) or mass < 0:
        raise ValueError("mass must be finite and nonnegative")
    if not math.isfinite(coupling) or coupling < 0:
        raise ValueError("relational coupling must be finite and nonnegative")


def relational_laplacian(weights):
    n = len(weights)
    _validate([0.0] * n, weights)
    return tuple(tuple((sum(weights[i]) if i == j else 0.0) - weights[i][j]
                       for j in range(n)) for i in range(n))


def boost_gradient(derivatives, velocity):
    """Transform scalar gradient (dt u, dx u) to boosted coordinates."""
    if len(derivatives) != 2 or not all(math.isfinite(x) for x in derivatives):
        raise ValueError("derivatives must be a finite (dt, dx) pair")
    if not math.isfinite(velocity) or abs(velocity) >= 1:
        raise ValueError("boost velocity must be finite and subluminal")
    gamma = 1.0 / math.sqrt(1.0 - velocity * velocity)
    dt, dx = derivatives
    return gamma * (dt + velocity * dx), gamma * (velocity * dt + dx)


def d_alembertian(second_derivatives):
    """Return box(phi) = -d_tt(phi) + d_xx(phi), signature (-,+)."""
    if len(second_derivatives) != 2 or not all(math.isfinite(x) for x in second_derivatives):
        raise ValueError("second derivatives must be a finite (dtt, dxx) pair")
    dtt, dxx = second_derivatives
    return -dtt + dxx


def lagrangian_density(fields, gradients, weights, mass=0.4, coupling=0.3):
    """L = -1/2 sum_A (partial phi_A)^2 - U(phi), metric (-,+)."""
    _validate(fields, weights)
    _parameters(mass, coupling)
    if len(gradients) != len(fields) or any(
        len(g) != 2 or not all(math.isfinite(x) for x in g) for g in gradients
    ):
        raise ValueError("one finite (dt, dx) gradient is required per field")
    kinetic = -0.5 * sum(-g[0]**2 + g[1]**2 for g in gradients)
    mass_term = -0.5 * mass**2 * sum(x*x for x in fields)
    relational = -0.5 * coupling * sum(
        weights[i][j] * (fields[i] - fields[j])**2
        for i in range(len(fields)) for j in range(i+1, len(fields))
    )
    return kinetic + mass_term + relational


def euler_lagrange_residuals(fields, boxes, weights, mass=0.4, coupling=0.3):
    """Residuals R_A = box(phi_A) - m^2 phi_A - kappa (L phi)_A."""
    _validate(fields, weights)
    _parameters(mass, coupling)
    if len(boxes) != len(fields) or not all(math.isfinite(x) for x in boxes):
        raise ValueError("one finite d'Alembertian value is required per field")
    lap = relational_laplacian(weights)
    return tuple(
        boxes[i] - mass**2 * fields[i]
        - coupling * sum(lap[i][j] * fields[j] for j in range(len(fields)))
        for i in range(len(fields))
    )


def energy_density(fields, time_derivatives, space_derivatives, weights,
                   mass=0.4, coupling=0.3):
    """Canonical Hamiltonian density for this quadratic multiplet."""
    _validate(fields, weights)
    _parameters(mass, coupling)
    n = len(fields)
    if len(time_derivatives) != n or len(space_derivatives) != n:
        raise ValueError("derivative arrays must match the field multiplet")
    values = tuple(fields) + tuple(time_derivatives) + tuple(space_derivatives)
    if not all(math.isfinite(x) for x in values):
        raise ValueError("field and derivative values must be finite")
    kinetic = 0.5 * sum(x*x for x in time_derivatives)
    gradient = 0.5 * sum(x*x for x in space_derivatives)
    mass_term = 0.5 * mass**2 * sum(x*x for x in fields)
    relational = 0.5 * coupling * sum(
        weights[i][j] * (fields[i] - fields[j])**2
        for i in range(n) for j in range(i+1, n)
    )
    return kinetic + gradient + mass_term + relational
