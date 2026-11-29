"""UPT-24: periodic graph-to-continuum operator refinement probe.

Tests centered cycle differences against smooth periodic continuum modes.
This is an operator-consistency experiment, not a full GENERIC-flow limit.
"""
from math import cos, pi, sin, sqrt, isfinite


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cycle_operators(n):
    if n < 5:
        raise ValueError("at least five nodes are required for this refinement probe")
    G = [[0.0]*n for _ in range(n)]
    K = [[0.0]*n for _ in range(n)]
    for i in range(n):
        j, k = (i+1) % n, (i-1) % n
        G[i][i] = 2.0
        G[i][j] -= 1.0
        G[i][k] -= 1.0
        K[i][j] += 1.0
        K[i][k] -= 1.0
    return tuple(map(tuple, G)), tuple(map(tuple, K))


def apply(A, v):
    return tuple(dot(row, v) for row in A)


def relative_error(actual, expected):
    denom = sqrt(dot(expected, expected))
    if denom == 0:
        raise ValueError("expected vector must have nonzero norm")
    return sqrt(sum((a-b)**2 for a, b in zip(actual, expected)))/denom


def refinement_case(n, mode=2):
    if n < 5 or mode < 1 or not isinstance(mode, int) or mode >= n//2:
        raise ValueError("invalid node count or Fourier mode")
    h = 2*pi/n
    x = tuple(i*h for i in range(n))
    f = tuple(sin(mode*xx) for xx in x)
    exact_d = tuple(mode*cos(mode*xx) for xx in x)
    exact_minus_d2 = tuple(mode*mode*sin(mode*xx) for xx in x)
    G, K = cycle_operators(n)
    discrete_d = tuple(v/(2*h) for v in apply(K, f))
    discrete_minus_d2 = tuple(v/(h*h) for v in apply(G, f))
    return {
        "n": n, "spacing": h, "mode": mode,
        "first_derivative_relative_error": relative_error(discrete_d, exact_d),
        "laplacian_relative_error": relative_error(discrete_minus_d2, exact_minus_d2),
    }


def run_refinement():
    return [refinement_case(n) for n in (16, 32, 64, 128)]


def observed_order(coarse_error, fine_error):
    if coarse_error <= 0 or fine_error <= 0:
        raise ValueError("errors must be positive")
    return 2.0 if coarse_error == fine_error else __import__("math").log(
        coarse_error/fine_error, 2.0
    )
