# UPT-35 — Local Constraints, Global Invariants, and the Constraint Hierarchy

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory  
**Status:** Exact finite-dimensional geometry and projector tests; no physical data.

## Abstract

This milestone tests whether one global quadratic constraint can be identified with the local fixed-length constraints of a coupled-spin network. For N nonzero block vectors \(x_i\in\mathbb R^d\), fixing every local norm \(|x_i|=r_i\) implies conservation of the global quadratic quantity \(E=\frac12\sum_i|x_i|^2\). The converse is false for N at least two: the global sphere allows radial norm transfer between blocks. The local product-of-spheres manifold has dimension \(N(d-1)\), whereas the global sphere has dimension \(Nd-1\), a dimension gap of \(N-1\). This establishes a precise inclusion, not equivalence.

## 1. Constraint sets

Define the local constraint manifold

\[
\mathcal M_{\rm loc}=\{(x_1,\ldots,x_N): |x_i|^2=r_i^2,\ i=1,\ldots,N\}
\]

and the global sphere

\[
\mathcal M_{\rm glob}=\{(x_1,\ldots,x_N):
\sum_i|x_i|^2=\sum_i r_i^2\}.
\]

Then

\[
\mathcal M_{\rm loc}\subsetneq\mathcal M_{\rm glob}
\quad (N\geq2).
\]

The inclusion is strict because the global equation fixes only the sum of squared block norms; it does not fix each summand.

## 2. Tangent spaces and projectors

At a point \(x=(x_1,\ldots,x_N)\), the tangent condition for each local sphere is

\[
x_i^T v_i=0\quad\text{for every }i.
\]

Its orthogonal projector is block diagonal:

\[
P_{\rm loc}=\operatorname{diag}(P_1,\ldots,P_N),
\qquad P_i=I_d-\frac{x_ix_i^T}{|x_i|^2}.
\]

The global sphere has only one tangent condition,

\[
\sum_i x_i^T v_i=0,
\]

and projector

\[
P_{\rm glob}=I_{Nd}-\frac{xx^T}{x^Tx}.
\]

Every local tangent vector is globally tangent, but not conversely. For equal block radii, the vector with \(v_1=x_1\), \(v_2=-x_2\), and all other blocks zero satisfies \(x^Tv=0\) while violating both local tangent conditions. It transfers norm between blocks without changing the total norm to first order.

## 3. Dimension count

The product manifold has dimension

\[
\dim\mathcal M_{\rm loc}=N(d-1),
\]

while

\[
\dim\mathcal M_{\rm glob}=Nd-1.
\]

Therefore

\[
\dim\mathcal M_{\rm glob}-\dim\mathcal M_{\rm loc}=N-1.
\]

For a network with four three-component spins, the local manifold has dimension 8 and the global sphere dimension 11. Three additional global-sphere tangent directions correspond to inter-spin radial redistribution.

## 4. Relation to UPT-28 and LLG

UPT-28 imposes a single global quadratic constraint on its phenomenological state. Classical fixed-length spins instead live on a product of local spheres. Local fixed lengths do imply a fixed sum of squared lengths, but replacing the local constraints with the sum loses N-1 independent restrictions.

Thus the current UPT-28 global constraint cannot be interpreted as equivalent to the local spin-length constraints. A future UPT model could include both local constraints and a global invariant, but then the global constraint is redundant if it is exactly the sum of the fixed local squared norms. A nontrivial global constraint would need a different conserved quantity, such as a coupling-dependent collective invariant, derived from the physical equations rather than imposed by analogy.

## 5. Computational checks

The implementation constructs both orthogonal projectors, checks symmetry and idempotence, compares their traces with the predicted manifold dimensions, and constructs an explicit global-tangent/local-nontangent radial-transfer vector. The example uses dimensionless vectors and verifies exact geometric identities to floating-point tolerance.

These are mathematical consistency tests, not experimental evidence.

## 6. Decision and next milestone

**UPT-35 result:** local constraints imply the global norm constraint, but the global norm constraint does not imply local constraints. The relation is a strict inclusion for networks with at least two blocks.

UPT-36 should test whether a coupling-dependent global invariant exists for a specified physical network and whether it is independent of the local spin-length invariants. If no such invariant is derived from the conventional equations, the correct conclusion is that the global UPT-28 constraint remains a modeling assumption rather than an emergent physical law.
