# UPT-33 — Local-Sphere Constrained Gradient Reduction

**Author:** Pablo Salvador Cardenas  
**Status:** Exact algebraic reduction of the LLG damping term; no empirical data.

## Derivation

For a unit spin \(\mathbf m_i\), define the tangent projector

\[
P_i=I-\mathbf m_i\mathbf m_i^T,\qquad
P_i^T=P_i,\quad P_i^2=P_i,\quad P_i\mathbf m_i=0.
\]

The vector identity

\[
\mathbf m_i\times(\mathbf m_i\times\mathbf H_i)
=\mathbf m_i(\mathbf m_i\cdot\mathbf H_i)-\mathbf H_i
=-P_i\mathbf H_i
\]

shows that the dissipative LLG term is

\[
\dot{\mathbf m}_i^{\rm damp}
=\frac{\gamma\alpha}{1+\alpha^2}P_i\mathbf H_i^{\rm eff}.
\]

Since \(\nabla_{\mathbf m_i}E=-\mathbf H_i^{\rm eff}\), this is a projected negative-gradient flow on the product manifold \((S^2)^N\). It preserves every local spin length and dissipates E:

\[
\frac{dE}{dt}
=-\frac{\gamma\alpha}{1+\alpha^2}
\sum_i|P_i\mathbf H_i^{\rm eff}|^2\leq0.
\]

The symmetric block-diagonal mobility is positive semidefinite and has one radial null direction per spin.

## Critical distinction from UPT-28

This derivation does **not** recover UPT-28's global constraint. It replaces that model's single global quadratic constraint with N independent local sphere constraints, in a 3N-dimensional state space. It also represents only the dissipative part of LLG; the skew precessional term remains omitted.

The reduction is therefore a mathematically exact decomposition of an established equation, not evidence that UPT-28 is a physical spin theory.

## Decision

A local constrained-gradient structure is present in standard LLG. The UPT research contribution must not claim this known structure as novel. A distinct UPT claim would require an additional, independently testable prediction beyond the standard LLG decomposition.
