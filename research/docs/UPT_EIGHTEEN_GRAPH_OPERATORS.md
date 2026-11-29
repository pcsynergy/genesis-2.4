# UPT-18 — Graph-Derived Reversible and Dissipative Operators

**Author:** Pablo Salvador Cardenas  
**Status:** finite graph construction and numerical identity checks; not a physical derivation.

## Objective

UPT-17 established that a GENERIC-style sum can combine reversible and dissipative sectors if the Poisson and friction operators satisfy degeneracy conditions. UPT-18 asks whether these operators can be constructed from a common relational graph rather than entered as unrelated matrices.

## Construction

Use the complete three-node cycle graph. Its symmetric graph Laplacian is

\[
G=\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&2\end{pmatrix},
\]

and an oriented cycle defines the skew matrix

\[
K=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
\]

Choose declared energy and entropy gradients

\[
e=(1,0,-1)^T,\qquad s=(0,1,-1)^T.
\]

Let \(P_v=I-vv^T/(v^Tv)\) project orthogonally away from v. Construct

\[
M=P_eGP_e,\qquad L=P_sKP_s.
\]

Thus M is symmetric positive-semidefinite, L is antisymmetric, M e=0 and L s=0 by construction. The GENERIC-style law \(\dot z=L e+M s\) therefore conserves the chosen energy to numerical precision and produces nonnegative entropy.

## Interpretation and limitation

The graph supplies the adjacency, Laplacian, and orientation. The projection constraints are explicit constitutive choices made to satisfy the degeneracy conditions; they are not yet derived from UPT's microscopic dynamics, symmetries, or measured data. The experiment is consequently a construction/consistency result, not evidence that nature uses these operators.

## Reproducibility

    python -m unittest research.tests.test_upt18_graph_operators -v
    python research/examples/upt18_graph_operators_experiment.py

Next, derive the projections from a constrained variational or microscopic graph process, then test graph-size scaling, topology dependence, and a continuum limit.
