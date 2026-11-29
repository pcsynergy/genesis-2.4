"""UPT-18: graph-constructed reversible and dissipative operators.

Operators are built from an oriented cycle and its graph Laplacian, then
projected onto constraint-compatible subspaces. This is a finite graph
construction; the projections encode degeneracy conditions explicitly.
"""
from math import isfinite, sqrt


def _dot(a,b): return sum(x*y for x,y in zip(a,b))
def _mv(A,x): return tuple(sum(v*w for v,w in zip(row,x)) for row in A)
def _transpose(A): return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))
def _mm(A,B):
    BT=_transpose(B)
    return tuple(tuple(_dot(row,col) for col in BT) for row in A)
def _sub(A,B): return tuple(tuple(A[i][j]-B[i][j] for j in range(len(A))) for i in range(len(A)))
def _norm(x): return sqrt(_dot(x,x))
def _projector(v):
    n=len(v); q=_dot(v,v)
    if q<=0: raise ValueError("projection vector must be nonzero")
    return tuple(tuple((1.0 if i==j else 0.0)-v[i]*v[j]/q for j in range(n)) for i in range(n))


def cycle_operators():
    """Return cycle adjacency, Laplacian, oriented skew operator, and gradients."""
    adjacency=((0.,1.,1.),(1.,0.,1.),(1.,1.,0.))
    laplacian=((2.,-1.,-1.),(-1.,2.,-1.),(-1.,-1.,2.))
    # Consistent orientation 0->1->2->0.
    skew=((0.,1.,-1.),(-1.,0.,1.),(1.,-1.,0.))
    grad_energy=(1.,0.,-1.)
    grad_entropy=(0.,1.,-1.)
    return adjacency,laplacian,skew,grad_energy,grad_entropy


def graph_generic_dynamics():
    adjacency,G,K,ge,gs=cycle_operators()
    Pe=_projector(ge); Ps=_projector(gs)
    # M is a projected graph Laplacian: symmetric and positive semidefinite.
    M=_mm(_mm(Pe,G),Pe)
    # L is the oriented graph's skew operator projected to ker(L grad S).
    L=_mm(_mm(Ps,K),Ps)
    ve=_mv(L,ge); vs=_mv(M,gs)
    velocity=tuple(a+b for a,b in zip(ve,vs))
    energy_rate=_dot(ge,velocity); entropy_rate=_dot(gs,velocity)
    return {
        "adjacency":adjacency,"graph_laplacian":G,"oriented_skew":K,
        "energy_gradient":ge,"entropy_gradient":gs,
        "poisson_operator":L,"friction_operator":M,
        "reversible_velocity":ve,"dissipative_velocity":vs,"velocity":velocity,
        "energy_rate":energy_rate,"entropy_rate":entropy_rate,
        "energy_degeneracy_residual":_norm(_mv(M,ge)),
        "entropy_degeneracy_residual":_norm(_mv(L,gs)),
        "poisson_antisymmetry_residual":max(abs(L[i][j]+L[j][i]) for i in range(3) for j in range(3)),
        "friction_symmetry_residual":max(abs(M[i][j]-M[j][i]) for i in range(3) for j in range(3)),
    }
