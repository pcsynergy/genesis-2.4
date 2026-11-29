"""UPT-23: Casimir-dependent nonlinear Poisson brackets on cycle graphs."""
from math import exp, isfinite, sqrt


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def matvec(A, x):
    return tuple(sum(v*w for v, w in zip(row, x)) for row in A)


def cycle_matrices(n):
    if n < 3:
        raise ValueError("cycle graph requires at least three nodes")
    A = [[0.0]*n for _ in range(n)]
    K = [[0.0]*n for _ in range(n)]
    for i in range(n):
        j = (i+1) % n
        A[i][j] = A[j][i] = 1.0
        K[i][j] += 1.0
        K[j][i] -= 1.0
    G = [[(sum(A[i]) if i == j else 0.0)-A[i][j]
          for j in range(n)] for i in range(n)]
    return tuple(map(tuple, G)), tuple(map(tuple, K))


def casimir_scaled_bracket(z, amplitude=0.05):
    z = tuple(float(x) for x in z)
    n = len(z)
    if n < 3 or any(not isfinite(x) for x in z):
        raise ValueError("state must be a finite vector with at least three nodes")
    if not isfinite(amplitude):
        raise ValueError("amplitude must be finite")
    casimir = sum(z)
    exponent = amplitude*casimir
    if abs(exponent) > 100:
        raise ValueError("bracket scale is out of range")
    rho = exp(exponent)
    _, K = cycle_matrices(n)
    L = tuple(tuple(rho*x for x in row) for row in K)
    # Since grad(C)=ones lies in ker(K), dL/dz_l is proportional
    # to the Casimir gradient and the Jacobiator vanishes.
    ones = tuple(1.0 for _ in range(n))
    dL = tuple(tuple(tuple(amplitude*L[i][j] for _ in range(n))
                     for j in range(n)) for i in range(n))
    return L, dL, ones, rho


def jacobi_residual(L, dL):
    n = len(L)
    maximum = 0.0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                value = 0.0
                for ell in range(n):
                    value += (L[i][ell]*dL[j][k][ell]
                              + L[j][ell]*dL[k][i][ell]
                              + L[k][ell]*dL[i][j][ell])
                maximum = max(maximum, abs(value))
    return maximum


def nonlinear_graph_dynamics(z, mobility_scale=0.2, bracket_amplitude=0.05):
    z = tuple(float(x) for x in z)
    n = len(z)
    if n < 3 or any(not isfinite(x) for x in z):
        raise ValueError("state must be a finite vector with at least three nodes")
    if not isfinite(mobility_scale) or mobility_scale < 0:
        raise ValueError("mobility_scale must be finite and nonnegative")
    G, K = cycle_matrices(n)
    e = tuple((i+1)*z[i] + 0.1*(i+1) for i in range(n))
    s = tuple(1.0 for _ in range(n))
    Gamma = tuple(tuple((1.0 if i == j else 0.0)
                        + mobility_scale*G[i][j] for j in range(n))
                  for i in range(n))
    Ge = matvec(Gamma, e)
    denom = dot(e, Ge)
    if denom <= 1e-12:
        raise ValueError("energy gradient gives singular constrained mobility")
    M = tuple(tuple(Gamma[i][j]-Ge[i]*Ge[j]/denom
                    for j in range(n)) for i in range(n))
    L, dL, _, rho = casimir_scaled_bracket(z, bracket_amplitude)
    rev, diss = matvec(L, e), matvec(M, s)
    velocity = tuple(rev[i]+diss[i] for i in range(n))
    return {
        "n": n, "state": z, "energy_gradient": e, "entropy_gradient": s,
        "bracket_scale": rho, "poisson_operator": L, "friction_operator": M,
        "reversible_velocity": rev, "dissipative_velocity": diss,
        "energy_rate": dot(e, velocity), "entropy_rate": dot(s, velocity),
        "jacobi_residual": jacobi_residual(L, dL),
        "casimir_residual": sqrt(dot(matvec(L, s), matvec(L, s))),
        "energy_constraint_residual": sqrt(dot(matvec(M, e), matvec(M, e))),
    }


def run_study():
    return [nonlinear_graph_dynamics(tuple(0.1*(i+1) for i in range(n)))
            for n in (3, 4, 5, 6, 8, 10, 12)]
