"""UPT-17: finite-dimensional GENERIC-style reversible/dissipative dynamics.

The model is a mathematical structure test, not a derived physical law.
State evolution: z_dot = L grad(E) + M grad(S), with L antisymmetric,
M symmetric positive-semidefinite, L grad(S)=0, and M grad(E)=0.
"""
from math import isfinite, sqrt


def _vector(values, name):
    result=tuple(float(v) for v in values)
    if not result or any(not isfinite(v) for v in result):
        raise ValueError(f"{name} must be a nonempty finite vector")
    return result


def _matrix(values, n, name):
    result=tuple(tuple(float(v) for v in row) for row in values)
    if len(result)!=n or any(len(row)!=n for row in result):
        raise ValueError(f"{name} must be square and match vector dimension")
    if any(not isfinite(v) for row in result for v in row):
        raise ValueError(f"{name} must be finite")
    return result


def _matvec(matrix, vector):
    return tuple(sum(a*b for a,b in zip(row,vector)) for row in matrix)


def _dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def _norm(a):
    return sqrt(_dot(a,a))


def generic_dynamics(energy_gradient, entropy_gradient, poisson, friction,
                     tolerance=1e-10):
    """Evaluate GENERIC structure and its energy/entropy rates."""
    ge=_vector(energy_gradient,"energy_gradient")
    gs=_vector(entropy_gradient,"entropy_gradient")
    if len(ge)!=len(gs) or not isfinite(tolerance) or tolerance<=0:
        raise ValueError("gradient dimensions or tolerance invalid")
    n=len(ge); L=_matrix(poisson,n,"poisson"); M=_matrix(friction,n,"friction")
    if any(abs(L[i][j]+L[j][i])>tolerance for i in range(n) for j in range(n)):
        raise ValueError("Poisson operator must be antisymmetric")
    if any(abs(M[i][j]-M[j][i])>tolerance for i in range(n) for j in range(n)):
        raise ValueError("friction operator must be symmetric")
    # Sylvester's criterion is not sufficient for semidefinite matrices;
    # use all principal minors for these deliberately small test matrices.
    import itertools
    for size in range(1,n+1):
        for indices in itertools.combinations(range(n),size):
            minor=tuple(tuple(M[i][j] for j in indices) for i in indices)
            if _determinant(minor)<-tolerance:
                raise ValueError("friction operator must be positive semidefinite")
    lgs=_matvec(L,gs); mge=_matvec(M,ge)
    reversible=_matvec(L,ge); dissipative=_matvec(M,gs)
    velocity=tuple(a+b for a,b in zip(reversible,dissipative))
    return {
        "velocity":velocity,
        "reversible_velocity":reversible,
        "dissipative_velocity":dissipative,
        "energy_rate":_dot(ge,velocity),
        "entropy_rate":_dot(gs,velocity),
        "poisson_entropy_degeneracy_residual":_norm(lgs),
        "friction_energy_degeneracy_residual":_norm(mge),
        "poisson_antisymmetry_residual":max(abs(L[i][j]+L[j][i]) for i in range(n) for j in range(n)),
        "friction_symmetry_residual":max(abs(M[i][j]-M[j][i]) for i in range(n) for j in range(n)),
        "structure_valid":_norm(lgs)<=tolerance and _norm(mge)<=tolerance,
    }


def _determinant(matrix):
    n=len(matrix)
    if n==1: return matrix[0][0]
    return sum((1 if j%2==0 else -1)*matrix[0][j]*
               _determinant(tuple(tuple(matrix[i][k] for k in range(n) if k!=j)
                                   for i in range(1,n))) for j in range(n))


def canonical_demo():
    return generic_dynamics(
        (1.0,0.0,0.0),(0.0,1.0,0.0),
        ((0.0,0.0,1.0),(0.0,0.0,0.0),(-1.0,0.0,0.0)),
        ((0.0,0.0,0.0),(0.0,1.0,0.0),(0.0,0.0,1.0)),
    )
