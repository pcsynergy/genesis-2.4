"""UPT-19: graph-size and topology study of GENERIC-style operators.

The projection constraints are explicit constitutive choices. This module
compares finite paths, cycles, and complete graphs; it does not derive a
microscopic law or establish a continuum limit.
"""
from math import cos, pi, sqrt


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def matvec(A, x):
    return tuple(sum(v*w for v, w in zip(row, x)) for row in A)


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def matmul(A, B):
    BT = transpose(B)
    return tuple(tuple(dot(row, col) for col in BT) for row in A)


def norm(x):
    return sqrt(dot(x, x))


def projector(v):
    q = dot(v, v)
    if q <= 0:
        raise ValueError("projection vector must be nonzero")
    n = len(v)
    return tuple(tuple((1.0 if i == j else 0.0) - v[i]*v[j]/q
                       for j in range(n)) for i in range(n))


def graph_matrices(n, topology):
    """Return adjacency, Laplacian, and skew edge-orientation matrix."""
    if n < 3:
        raise ValueError("n must be at least 3")
    if topology == "cycle":
        edges = [(i, (i+1) % n) for i in range(n)]
    elif topology == "path":
        edges = [(i, i+1) for i in range(n-1)]
    elif topology == "complete":
        edges = [(i, j) for i in range(n) for j in range(i+1, n)]
    else:
        raise ValueError("topology must be cycle, path, or complete")
    A = [[0.0]*n for _ in range(n)]
    K = [[0.0]*n for _ in range(n)]
    for i, j in edges:
        A[i][j] = A[j][i] = 1.0
        K[i][j], K[j][i] = 1.0, -1.0
    G = [[(sum(A[i]) if i == j else 0.0) - A[i][j]
          for j in range(n)] for i in range(n)]
    return tuple(map(tuple, A)), tuple(map(tuple, G)), tuple(map(tuple, K))


def graph_generic_dynamics(n, topology):
    """Build projected L,M and report structural and activity diagnostics."""
    A, G, K = graph_matrices(n, topology)
    # Fixed, declared gradients: energy contrast across endpoints and
    # entropy support on the first two nodes.
    e = tuple(1.0 if i == 0 else (-1.0 if i == n-1 else 0.0)
              for i in range(n))
    s = tuple(1.0 if i in (0, 1) else 0.0 for i in range(n))
    Pe, Ps = projector(e), projector(s)
    M = matmul(matmul(Pe, G), Pe)
    L = matmul(matmul(Ps, K), Ps)
    rev, diss = matvec(L, e), matvec(M, s)
    velocity = tuple(a+b for a, b in zip(rev, diss))
    energy_rate, entropy_rate = dot(e, velocity), dot(s, velocity)
    # The lowest Fourier-mode Rayleigh quotient is a continuum-inspired
    # scaling probe only for periodic cycle graphs.
    scaled_mode = None
    if topology == "cycle":
        mode = tuple(cos(2*pi*i/n) for i in range(n))
        gm = matvec(G, mode)
        scaled_mode = n*n*dot(mode, gm)/dot(mode, mode)
    return {
        "n": n, "topology": topology, "edge_count": len([1 for i in range(n)
            for j in range(i+1, n) if A[i][j] != 0.0]),
        "energy_gradient": e, "entropy_gradient": s,
        "reversible_norm": norm(rev), "dissipative_norm": norm(diss),
        "energy_rate": energy_rate, "entropy_rate": entropy_rate,
        "energy_degeneracy_residual": norm(matvec(M, e)),
        "entropy_degeneracy_residual": norm(matvec(L, s)),
        "poisson_antisymmetry_residual": max(abs(L[i][j]+L[j][i])
            for i in range(n) for j in range(n)),
        "friction_symmetry_residual": max(abs(M[i][j]-M[j][i])
            for i in range(n) for j in range(n)),
        "friction_min_quadratic_basis": min(dot(tuple(1.0 if k == j else 0.0
            for k in range(n)), matvec(M, tuple(1.0 if k == j else 0.0
            for k in range(n))) for j in range(n)),
        "cycle_scaled_fourier_rayleigh": scaled_mode,
    }


def run_study():
    cases = [(n, "cycle") for n in (3, 4, 6, 8, 12, 16)]
    cases += [(n, "path") for n in (3, 4, 6, 8, 12, 16)]
    cases += [(n, "complete") for n in (4, 6, 8)]
    return [graph_generic_dynamics(n, topology) for n, topology in cases]
