# UPT-40 — P-LOVE Stress-Energy Tensor and Covariant Conservation

**Author:** Pablo Salvador Cardenas  
**Framework:** P-LOVE / One Time Field Theory / Unified Potential Theory  
**Status:** Standard classical field-theory derivation; algebraic tests; no empirical validation.

## Abstract

UPT-40 derives the Hilbert stress-energy tensor for the graph-coupled scalar multiplet introduced in UPT-39 and establishes its on-shell conservation identity. The matter fields are placed on a prescribed curved spacetime, with the internal relational graph entering through a scalar potential. The result is the conventional stress tensor of minimally coupled scalar fields. It supplies a consistent matter source for a gravitational theory but does not specify or validate gravitational field equations.

## 1. Curved-background action

Let \((\mathcal M,g_{\mu\nu})\) be a prescribed Lorentzian spacetime, and let \(\phi_A\), \(A=1,\ldots,N\), be real scalar fields. Let \(W_{AB}=W_{BA}\geq0\), \(W_{AA}=0\), and let \(L=D-W\) be the internal graph Laplacian. Define
\[
U(\boldsymbol\phi)=\frac12m^2\sum_A\phi_A^2+
\frac{\kappa}{2}\sum_{A<B}w_{AB}(\phi_A-\phi_B)^2.
\]
The minimally coupled action is
\[
S_m=\int_{\mathcal M}d^dx\sqrt{-g}\left[
-\frac12\sum_Ag^{\mu\nu}\nabla_\mu\phi_A\nabla_\nu\phi_A
-U(\boldsymbol\phi)\right].
\]
The graph is internal structure: it has no spacetime indices and does not select a preferred spacetime direction.

## 2. Field equations

Variation with respect to each scalar gives
\[
\Box_g\phi_A-\frac{\partial U}{\partial\phi_A}=0,
\qquad
\Box_g\phi_A=g^{\mu\nu}\nabla_\mu\nabla_\nu\phi_A.
\]
For the quadratic graph potential,
\[
\Box_g\boldsymbol\phi-m^2\boldsymbol\phi-\kappa L\boldsymbol\phi=0.
\]

## 3. Hilbert stress-energy tensor

Use the convention
\[
T_{\mu\nu}=-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}}.
\]
Metric variation yields
\[
T_{\mu\nu}=\sum_A\nabla_\mu\phi_A\nabla_\nu\phi_A
-g_{\mu\nu}\left[
\frac12\sum_A\nabla_\alpha\phi_A\nabla^\alpha\phi_A+U(\boldsymbol\phi)
\right].
\]
The graph interaction contributes through \(U\) and therefore through the term proportional to \(g_{\mu\nu}\). It does not create an independent tensorial force term.

## 4. Covariant conservation

Taking the covariant divergence and using metric compatibility and the fact that each \(\phi_A\) is a scalar gives
\[
\nabla^\mu T_{\mu\nu}
=\sum_A\left(\Box_g\phi_A-
\frac{\partial U}{\partial\phi_A}\right)\nabla_\nu\phi_A.
\]
Consequently, on solutions of the Euler-Lagrange equations,
\[
\boxed{\nabla^\mu T_{\mu\nu}=0.}
\]
This is the standard diffeomorphism-invariance identity for minimally coupled matter. Off shell, the divergence is proportional to the field-equation residuals; conservation is not an independent extra postulate.

## 5. Flat 1+1 component audit

For \(\eta_{\mu\nu}=\mathrm{diag}(-1,+1)\), the components are
\[
T_{00}=\frac12\sum_A[(\partial_t\phi_A)^2+
(\partial_x\phi_A)^2]+U,
\]
\[
T_{01}=\sum_A(\partial_t\phi_A)(\partial_x\phi_A),
\qquad
T_{11}=\frac12\sum_A[(\partial_t\phi_A)^2+
(\partial_x\phi_A)^2]-U.
\]
The accompanying implementation tests symmetry of the tensor, nonnegative energy density for the chosen nonnegative quadratic potential, the field-equation residuals, and the off-shell divergence identity. The on-shell experiment sets \(\Box\phi_A=\partial U/\partial\phi_A\) and verifies that the divergence vanishes to numerical tolerance. This is an algebraic consistency test, not a numerical evolution or physical measurement.

## 6. What this does—and does not—establish

**Established within the model:** the metric variation of the stated minimally coupled scalar action; the stress-energy expression; the on-shell covariant conservation identity; and a flat 1+1 component-level numerical check.

**Not established:** a new gravitational law, a novel stress-energy contribution beyond the scalar potential, dynamical metric equations, quantum corrections, measured values of \(m\), \(\kappa\), or \(w_{AB}\), or empirical evidence that P-LOVE describes a physical field.

A full gravity-backreaction program would require a specified gravitational action and consistent field equations. In particular, the Einstein tensor vanishes identically in 1+1 dimensions, so the present 1+1 model is not a nontrivial Einstein-gravity test. A 3+1 extension and comparison with standard scalar-field cosmology would be required before discussing gravitational phenomenology.

## 7. Conclusion

UPT-40 shows that the graph-coupled P-LOVE scalar multiplet admits the standard Hilbert stress-energy tensor and that this tensor is covariantly conserved when the scalar field equations hold. The relational graph changes the scalar potential and hence the stress-energy density, but it does not by itself generate a new gravitational interaction. The result is a consistent matter-sector extension of UPT-39 on a prescribed curved background, not a completed unified or gravitational theory.
