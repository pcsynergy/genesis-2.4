# UPT-39 — Lorentz-Covariant P-LOVE Multiplet and Relational Field Action

**Author:** Pablo Salvador Cardenas  
**Framework:** P-LOVE Field Theory / One Time Field Theory / Unified Potential Theory  
**Status:** Classical field-theory derivation on fixed 1+1 Minkowski spacetime; algebraic and synthetic tests only.

## Abstract

UPT-39 lifts the finite graph formulation of P-LOVE into a Lorentz-covariant multiplet of real scalar fields on fixed flat spacetime. The potential is represented by field components \(\phi_A(x)\); relational structure is encoded by a symmetric nonnegative weighted graph Laplacian acting in the internal component space; the common field mode is the graph's zero mode. A quadratic action yields coupled Klein-Gordon equations. The Lagrangian density is Lorentz scalar, the equations transform covariantly, and the internal collective mode is unaffected by relational coupling. This is a conventional multi-scalar field theory with graph-structured mass mixing—not a new physical interaction and not a theory of gravity.

## 1. Spacetime and internal relational structure

Use 1+1 Minkowski spacetime with metric \(\eta_{\mu\nu}=\mathrm{diag}(-1,+1)\). Let \(A=1,\ldots,N\) label scalar components, not spacetime dimensions. Let \(w_{AB}=w_{BA}\geq0\), \(w_{AA}=0\), define an internal graph and its Laplacian \(L=D-W\).

The P-LOVE correspondence is operational:
- **P (potential):** the multiplet \(\phi_A(x)\).
- **LOVE (relationship):** the nonnegative symmetric couplings \(w_{AB}\) and their strength \(\kappa\).
- **FIELD (shared foundation):** the common Minkowski spacetime and the collective internal graph mode.

The mapping is a model definition, not an identification of human love with a physical force.

## 2. Action

Consider the action
\[
S=\int d^2x\,\mathcal L,
\]
with
\[
\mathcal L=-\frac12\sum_A\partial_\mu\phi_A\partial^\mu\phi_A
-\frac12m^2\sum_A\phi_A^2
-\frac{\kappa}{2}\sum_{A<B}w_{AB}(\phi_A-\phi_B)^2.
\]
Every term is a Lorentz scalar. The internal graph affects component-space coupling but introduces no preferred spacetime direction.

## 3. Euler-Lagrange equations

Variation with respect to \(\phi_A\) gives
\[
\Box\phi_A-m^2\phi_A-\kappa\sum_B L_{AB}\phi_B=0,
\qquad \Box=-\partial_t^2+\partial_x^2.
\]
In vector notation:
\[
\Box\boldsymbol\phi-m^2\boldsymbol\phi-\kappa L\boldsymbol\phi=0.
\]
The graph Laplacian is symmetric positive semidefinite. For a connected graph it has one zero eigenvector proportional to \(\mathbf 1\); other eigenvalues are positive. Decomposing into graph eigenmodes gives
\[
\Box\psi_r-(m^2+\kappa\lambda_r)\psi_r=0.
\]
Thus the common mode \(\lambda_0=0\) has mass parameter \(m\), while relational difference modes have increased mass-squared \(m^2+\kappa\lambda_r\) for \(\kappa\geq0\).

## 4. Energy and stability

The canonical energy density is
\[
\mathcal H=\frac12\sum_A\left[(\partial_t\phi_A)^2+
(\partial_x\phi_A)^2+m^2\phi_A^2\right]
+\frac{\kappa}{2}\sum_{A<B}w_{AB}(\phi_A-\phi_B)^2.
\]
For \(m^2\geq0\) and \(\kappa\geq0\), it is nonnegative. This is the standard positive-energy result for this quadratic model.

## 5. Covariance tests

The scalar gradients transform under a boost of speed \(v\), \(|v|<1\), as
\[
\partial_{t'}\phi=\gamma(\partial_t\phi+v\partial_x\phi),\qquad
\partial_{x'}\phi=\gamma(v\partial_t\phi+\partial_x\phi),
\quad \gamma=(1-v^2)^{-1/2}.
\]
The contraction \(- (\partial_t\phi)^2+(\partial_x\phi)^2\) is invariant. The d'Alembertian is also invariant when the full Hessian, including mixed derivatives, is transformed. The tests compare Lagrangian densities before and after boosts, verify the d'Alembertian invariant, check the zero-mode cancellation, and inspect the positive canonical energy.

## 6. Interpretation and limits

UPT-38's graph consensus dynamics are dissipative and first order in time. UPT-39 is a separate conservative, second-order relativistic field model. They are related by the same internal graph Laplacian, but they are not the same dynamics. A bridge between them would require a specified dissipative limit or open-system mechanism.

This construction does not demonstrate a new force, derive Einstein gravity, establish a quantum field theory, or supply measured coupling constants. The graph weights and coupling are free model parameters. Empirical relevance would require a physical system, an operational mapping from observations to \(\phi_A\), parameter identification on independent data, and predictions that outperform established coupled-scalar models.

## 7. Decision

**UPT-39 result:** a Lorentz-covariant P-LOVE scalar multiplet can be written consistently on fixed 1+1 Minkowski spacetime. Its collective internal mode is uncoupled from graph-difference interactions, while relational modes acquire graph-eigenvalue-dependent mass terms. This is a mathematically valid conventional field-theory prototype, not empirical validation of P-LOVE as a fundamental theory.
