"""UPT-20: constrained Onsager derivation of a dissipative graph operator.

The friction operator is obtained by minimizing a quadratic dissipation
functional subject to instantaneous energy conservation. The reversible
operator is an oriented-cycle generator with a constant-sum Casimir.
This is a finite-dimensional constitutive model, not physical microphysics.
"""
from math import isfinite, sqrt


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def matvec(A, x):
    return tuple(sum(v*w for v, w in zip(row, x)) for row in A)


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def matmul(A, B):
    BT = transpose(B)
    return tuple(tuple(dot(row, col) for col in BT) for row in A)


def graph_laplacian(n):
    if n < 3:
        raise ValueError("cycle graph requires at least three nodes")
    A = [[0.0]*n for _ in range(n)]
    for i in range(n):
        j = (i+1) % n
        A[i][j] = A[j][i] = 1.0
    return tuple(tuple((sum(A[i]) if i == j else 0.0)-A[i][j]
                       for j in range(n)) for i in range(n))


def oriented_cycle(n):
    if n < 3:
        raise ValueError("cycle graph requires at least three nodes")
    K = [[0.0]*n for _ in range(n)]
    for i in range(n):
        j = (i+1) % n
        K[i][j] += 1.0
        K[j][i] -= 1.0
    return tuple(map(tuple, K))


def constrained_onsager_operator(energy_gradient, mobility):
    """Derive M from min_v 1/2 v^T Γ^-1 v - s^T v, e·v=0.

    Γ is a symmetric positive-definite mobility matrix. The result is
    M = Γ - Γ e e^T Γ / (e^T Γ e), the Schur-complement constrained mobility.
    """
    e = tuple(float(x) for x in energy_gradient)
    n = len(e)
    G = tuple(tuple(float(x) for x in row) for row in mobility)
    if n == 0 or len(G) != n or any(len(row) != n for row in G):
        raise ValueError("mobility must be square and match nonempty gradient")
    if any(not isfinite(x) for x in e) or any(
        not isfinite(x) for row in G for x in row
    ):
        raise ValueError("inputs must be finite")
    if dot(e, e) <= 0:
        raise ValueError("energy gradient must be nonzero")
    if any(abs(G[i][j]-G[j][i]) > 1e-10 for i in range(n) for j in range(n)):
        raise ValueError("mobility must be symmetric")
    # Positive definiteness is verified by Cholesky factorization.
    _cholesky(G)
    Ge = matvec(G, e)
    denominator = dot(e, Ge)
    if denominator <= 0:
        raise ValueError("energy-constrained mobility is singular")
    M = tuple(tuple(G[i][j]-Ge[i]*Ge[j]/denominator
                   for j in range(n)) for i in range(n))
    return M


def _cholesky(A):
    n = len(A)
    L = [[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            value = A[i][j]-sum(L[i][k]*L[j][k] for k in range(j))
            if i == j:
                if value <= 1e-12:
                    raise ValueError("mobility must be positive definite")
                L[i][j] = sqrt(value)
            else:
                L[i][j] = value/L[j][j]
    return L


def derive_graph_dynamics(n, mobility_scale=0.5):
    if not isfinite(mobility_scale) or mobility_scale < 0:
        raise ValueError("mobility_scale must be finite and nonnegative")
    G = graph_laplacian(n)
    K = oriented_cycle(n)
    # Γ = I + α graph-Laplacian is positive definite for α >= 0.
    Gamma = tuple(tuple((1.0 if i == j else 0.0)
                        + mobility_scale*G[i][j] for j in range(n))
                  for i in range(n))
    e = tuple(1.0 if i == 0 else (-1.0 if i == n-1 else 0.0)
              for i in range(n))
    s = tuple(1.0 for _ in range(n))
    M = constrained_onsager_operator(e, Gamma)
    reversible = matvec(K, e)
    dissipative = matvec(M, s)
    velocity = tuple(a+b for a, b in zip(reversible, dissipative))
    return {
        "n": n, "graph_laplacian": G, "mobility": Gamma,
        "poisson_operator": K, "friction_operator": M,
        "energy_gradient": e, "entropy_gradient": s,
        "reversible_velocity": reversible, "dissipative_velocity": dissipative,
        "velocity": velocity,
        "energy_rate": dot(e, velocity), "entropy_rate": dot(s, velocity),
        "energy_constraint_residual": sqrt(dot(matvec(M, e), matvec(M, e))),
        "entropy_casimir_residual": sqrt(dot(matvec(K, s), matvec(K, s))),
        "friction_symmetry_residual": max(abs(M[i][j]-M[j][i])
            for i in range(n) for j in range(n)),
        "poisson_skew_residual": max(abs(K[i][j]+K[j][i])
            for i in range(n) for j in range(n)),
        "onsager_stationarity_residual": _stationarity_residual(
            M, Gamma, e, s
        ),
    }


def _stationarity_residual(M, Gamma, e, s):
    """Check Γ^-1 v - s + λe = 0 via Γ^-1 solve, without matrix inversion."""
    # M s is the constrained minimizer. Solve Γ q = v by Cholesky.
    v = matvec(M, s)
    L = _cholesky(Gamma)
    y = [0.0]*len(v)
    for i in range(len(v)):
        y[i] = (v[i]-sum(L[i][k]*y[k] for k in range(i)))/L[i][i]
    q = [0.0]*len(v)
    for i in reversed(range(len(v))):
        q[i] = (y[i]-sum(L[k][i]*q[k] for k in range(i+1, len(v))))/L[i][i]
    # KKT multiplier λ is chosen by least squares along e.
    residual = [q[i]-s[i] for i in range(len(v))]
    lam = -dot(e, residual)/dot(e, e)
    residual = [residual[i]+lam*e[i] for i in range(len(v))]
    return sqrt(dot(residual, residual))
