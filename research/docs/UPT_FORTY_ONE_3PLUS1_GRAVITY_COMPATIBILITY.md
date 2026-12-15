# UPT-41 — 3+1 P-LOVE Stress-Energy and Einstein-Source Compatibility

**Author:** Pablo Salvador Cardenas  
**Framework:** P-LOVE / One Time Field Theory / Unified Potential Theory  
**Status:** Standard classical scalar-field construction; analytic identities and synthetic algebraic tests; no empirical validation.

## Abstract

UPT-41 extends the P-LOVE graph-coupled scalar multiplet to 3+1-dimensional Minkowski spacetime and constructs its symmetric stress-energy tensor. The tensor is then scaled by \(8\pi G\) to form the matter source appearing in the conventional Einstein equation. The field-equation residual identity implies stress-energy conservation on shell, and hence compatibility with the contracted Bianchi identity. This is a matter-sector consistency audit, not a solution of the Einstein equations, a new gravitational theory, or evidence for a new force.

## 1. Matter action and internal graph

Let spacetime have signature \((-+++ )\), and let \(\phi_A\) be real scalar fields. The internal graph has symmetric nonnegative weights \(w_{AB}\), zero diagonal, and Laplacian \(L=D-W\). Define
\[
U(\boldsymbol\phi)=\frac12m^2\sum_A\phi_A^2+
\frac{\kappa}{2}\sum_{A<B}w_{AB}(\phi_A-\phi_B)^2.
\]
On a prescribed metric \(g_{\mu\nu}\), the minimally coupled action is
\[
S_m=\int d^4x\sqrt{-g}\left[
-\frac12\sum_Ag^{\mu\nu}\nabla_\mu\phi_A\nabla_\nu\phi_A-U
\right].
\]
The Euler-Lagrange equations are
\[
\Box_g\phi_A-\frac{\partial U}{\partial\phi_A}=0,
\quad
\Box_g\boldsymbol\phi-m^2\boldsymbol\phi-\kappa L\boldsymbol\phi=0.
\]

## 2. Stress-energy tensor in four dimensions

Metric variation with
\(T_{\mu\nu}=-2(\sqrt{-g})^{-1}\delta S_m/\delta g^{\mu\nu}\)
gives
\[
T_{\mu\nu}=\sum_A\nabla_\mu\phi_A\nabla_\nu\phi_A
-g_{\mu\nu}\left[
\frac12\sum_A\nabla_\alpha\phi_A\nabla^\alpha\phi_A+U
\right].
\]
This is the standard Hilbert tensor for minimally coupled real scalar fields. The graph interactions enter through the scalar potential \(U\), not through an independently postulated gravitational tensor.

In local Minkowski coordinates, writing \(\dot\phi_A=\partial_t\phi_A\) and \(\partial_i\phi_A\) for spatial derivatives,
\[
T_{00}=\frac12\sum_A\left[\dot\phi_A^2+|\nabla\phi_A|^2\right]+U,
\]
\[
T_{0i}=\sum_A\dot\phi_A\partial_i\phi_A,
\]
\[
T_{ij}=\sum_A\partial_i\phi_A\partial_j\phi_A+
\delta_{ij}\left[
\frac12\sum_A\dot\phi_A^2-
\frac12\sum_A|\nabla\phi_A|^2-U
\right].
\]
For the stated nonnegative quadratic potential, \(T_{00}\geq0\).

## 3. Einstein-source compatibility

The conventional Einstein equation with cosmological constant is
\[
G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G T_{\mu\nu}.
\]
The contracted Bianchi identity and metric compatibility imply
\[
\nabla^\mu G_{\mu\nu}=0,
\qquad \nabla^\mu g_{\mu\nu}=0.
\]
Therefore any solution of this equation with constant \(G\) and \(\Lambda\) requires
\[
\nabla^\mu T_{\mu\nu}=0.
\]
For the scalar multiplet, direct differentiation gives
\[
\nabla^\mu T_{\mu\nu}
=\sum_A\left(\Box_g\phi_A-
\frac{\partial U}{\partial\phi_A}\right)\nabla_\nu\phi_A.
\]
Thus the matter equations imply the required conservation law. Conversely, this is a consistency condition on admissible coupled solutions; it does not independently determine the metric.

## 4. Synthetic flat-space audit

The implementation computes the full symmetric 4x4 tensor, the source \(8\pi G T_{\mu\nu}\), and the flat-space divergence identity from field-equation residuals. Tests check tensor symmetry, positive energy density for the chosen potential, spatial stress components, source scaling, on-shell conservation, and the off-shell residual identity.

The example sets the d'Alembertian values to the potential gradient, making the field-equation residuals vanish. The resulting divergence and source divergence vanish to floating-point tolerance. This is a controlled algebraic consistency check, not a numerical solution of coupled matter-gravity evolution and not experimental data.

## 5. Scope and limitations

**Established within this model:** the conventional 3+1 scalar-multiplet stress tensor; its source scaling in the Einstein equation; and the on-shell conservation condition required by the contracted Bianchi identity.

**Not established:** a new gravitational interaction, a novel Einstein equation, a solution for \(g_{\mu\nu}\), cosmological predictions, quantum corrections, fitted physical coupling constants, or empirical validation of P-LOVE.

A complete backreaction study would require solving the coupled Einstein-scalar initial-value problem, satisfying the Hamiltonian and momentum constraints, and checking stable evolution against established scalar-field gravity results. The present implementation does not perform those steps.

## 6. Conclusion

UPT-41 establishes that the P-LOVE graph-coupled scalar multiplet can serve as a conventional matter source in 3+1 Einstein gravity without violating the conservation condition imposed by the contracted Bianchi identity, provided the scalar field equations hold. The internal graph changes the scalar potential and stress-energy distribution. It does not, by itself, define a new gravitational theory. The next technically meaningful test is a constrained Einstein-scalar evolution or a homogeneous FLRW reduction with explicit initial constraints and comparison to standard scalar-field cosmology.
