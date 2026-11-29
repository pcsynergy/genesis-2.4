"""UPT-22: Jacobi stress test for naive state-dependent cycle brackets.

The experiment tests L(z)=rho(z)K with a generic linear exponent on cycle
skew matrices. It is designed to identify where the 3-D special case fails.
"""
from math import exp, isfinite


def cycle_skew(n):
    if n < 3:
        raise ValueError("n must be at least three")
    K = [[0.0]*n for _ in range(n)]
    for i in range(n):
        j = (i+1) % n
        K[i][j] += 1.0
        K[j][i] -= 1.0
    return tuple(map(tuple, K))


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


def naive_bracket_diagnostics(n, state=None):
    K = cycle_skew(n)
    z = tuple(0.1*(i+1) for i in range(n)) if state is None else tuple(state)
    if len(z) != n or any(not isfinite(x) for x in z):
        raise ValueError("state must be a finite n-vector")
    # Deliberately generic coefficient vector, not aligned with Casimirs.
    a = tuple(0.3 if i == 0 else (-0.2 if i == 1 else 0.1+0.01*i)
              for i in range(n))
    exponent = sum(a[i]*z[i] for i in range(n))
    if abs(exponent) > 100:
        raise ValueError("bracket scale is out of range")
    rho = exp(exponent)
    L = tuple(tuple(rho*K[i][j] for j in range(n)) for i in range(n))
    dL = tuple(tuple(tuple(a[ell]*L[i][j] for ell in range(n))
                     for j in range(n)) for i in range(n))
    return {
        "n": n, "rho": rho, "jacobi_residual": jacobi_residual(L, dL),
        "bracket": L, "generic_exponent_gradient": a,
    }


def run_stress_test():
    return [naive_bracket_diagnostics(n) for n in (3, 4, 5, 6, 7, 8, 9)]
