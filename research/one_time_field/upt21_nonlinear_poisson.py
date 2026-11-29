"""UPT-21: nonlinear three-state Poisson bracket and constrained Onsager flow.

A state-dependent positive scalar multiplies a rank-two constant Poisson
tensor in three dimensions. The Jacobi identity is checked explicitly.
"""
from math import exp, isfinite, sqrt


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def matvec(A, x):
    return tuple(sum(v*w for v, w in zip(row, x)) for row in A)


def nonlinear_poisson(z, amplitude=0.2):
    z = tuple(float(x) for x in z)
    if len(z) != 3 or any(not isfinite(x) for x in z):
        raise ValueError("state must be a finite three-vector")
    K = ((0.0, 1.0, -1.0), (-1.0, 0.0, 1.0), (1.0, -1.0, 0.0))
    a = (0.3, -0.2, 0.1)
    exponent = dot(a, z)
    if not isfinite(amplitude) or abs(amplitude*exponent) > 100:
        raise ValueError("state-dependent bracket scale is out of range")
    rho = exp(amplitude*exponent)
    L = tuple(tuple(rho*x for x in row) for row in K)
    # dL[i][j][k] = partial L_ij / partial z_k
    dL = tuple(tuple(tuple(amplitude*a[k]*L[i][j] for k in range(3))
                     for j in range(3)) for i in range(3))
    return L, dL, rho


def jacobi_residual(L, dL):
    """Maximum coordinate Jacobiator |L_il d_l L_jk + cyclic|."""
    residual = 0.0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                value = 0.0
                for ell in range(3):
                    value += (L[i][ell]*dL[j][k][ell]
                              + L[j][ell]*dL[k][i][ell]
                              + L[k][ell]*dL[i][j][ell])
                residual = max(residual, abs(value))
    return residual


def nonlinear_dynamics(z, mobility_scale=0.25):
    z = tuple(float(x) for x in z)
    if len(z) != 3 or any(not isfinite(x) for x in z):
        raise ValueError("state must be a finite three-vector")
    if not isfinite(mobility_scale) or mobility_scale < 0:
        raise ValueError("mobility_scale must be finite and nonnegative")
    # Nonlinear energy E = 1/2 z^T diag(1,2,3) z + c.z.
    e = (z[0]+0.2, 2.0*z[1]-0.1, 3.0*z[2]+0.3)
    s = (1.0, 1.0, 1.0)
    G = ((2.0, -1.0, -1.0), (-1.0, 2.0, -1.0), (-1.0, -1.0, 2.0))
    Gamma = tuple(tuple((1.0 if i == j else 0.0)
                        + mobility_scale*G[i][j] for j in range(3))
                  for i in range(3))
    Ge = matvec(Gamma, e)
    denom = dot(e, Ge)
    if denom <= 1e-12:
        raise ValueError("energy gradient gives singular constrained mobility")
    M = tuple(tuple(Gamma[i][j]-Ge[i]*Ge[j]/denom
                    for j in range(3)) for i in range(3))
    L, dL, rho = nonlinear_poisson(z)
    rev, diss = matvec(L, e), matvec(M, s)
    velocity = tuple(rev[i]+diss[i] for i in range(3))
    return {
        "state": z, "energy_gradient": e, "entropy_gradient": s,
        "poisson_operator": L, "friction_operator": M,
        "reversible_velocity": rev, "dissipative_velocity": diss,
        "velocity": velocity, "energy_rate": dot(e, velocity),
        "entropy_rate": dot(s, velocity), "bracket_scale": rho,
        "jacobi_residual": jacobi_residual(L, dL),
        "casimir_residual": sqrt(dot(matvec(L, s), matvec(L, s))),
        "energy_constraint_residual": sqrt(dot(matvec(M, e), matvec(M, e))),
    }
