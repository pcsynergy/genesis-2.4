# UPT-21 — Nonlinear Poisson Bracket and Coupled Dynamics

**Author:** Pablo Salvador Cardenas  
**Status:** finite-dimensional nonlinear structural result; not a physical derivation.

## 1. Question

UPT-20 derived the dissipative operator from constrained Onsager minimization but retained a constant oriented-cycle reversible operator. UPT-21 asks whether a state-dependent reversible bracket can preserve the Poisson Jacobi identity while the dissipative sector remains energy-constrained.

## 2. State-dependent bracket

For three state variables, define the constant rank-two skew matrix

\[
K=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix},
\qquad K\mathbf 1=0.
\]

Let \(\rho(z)=\exp(a\cdot z)>0\) and \(L(z)=\rho(z)K\). The bracket is

\[
\{F,G\}=\nabla F^T L(z)\nabla G.
\]

Its coordinate Jacobiator is checked explicitly:

\[
J_{ijk}=L_{i\ell}\partial_\ell L_{jk}
+L_{j\ell}\partial_\ell L_{ki}
+L_{k\ell}\partial_\ell L_{ij}.
\]

For this three-dimensional rank-two form, the scalar multiplier preserves Jacobi: the associated Poisson vector is proportional to a fixed vector, and its dot product with its curl vanishes. The vector \(\mathbf 1\) remains a Casimir because \(L(z)\mathbf 1=0\).

## 3. Nonlinear energy and constrained dissipation

Use \(E(z)=\frac12(z_1^2+2z_2^2+3z_3^2)+0.2z_1-0.1z_2+0.3z_3\) and \(S(z)=z_1+z_2+z_3\). At each state, form \(e=\nabla E\), choose positive-definite \(\Gamma=I+\alpha G\), and derive

\[
M(z)=\Gamma-\frac{\Gamma e e^T\Gamma}{e^T\Gamma e}.
\]

The evolution is \(\dot z=L(z)e+M(z)\nabla S\). It obeys \(dE/dt=0\) and \(dS/dt=\nabla S^TM(z)\nabla S\geq0\), provided the declared assumptions hold.

## 4. Numerical tests

The implementation tests three distinct states, exact analytic derivatives of \(L(z)\), coordinate Jacobi residuals, the Casimir identity, energy conservation, positive entropy production, and activity of both sectors.

## 5. Limits and next gate

The scalar-multiplied rank-two bracket is a special three-dimensional construction. It does not establish a general state-dependent Poisson tensor in arbitrary dimension. A general extension requires solving the Jacobi constraints for all state-dependent structure coefficients and testing rank changes, singular leaves, and boundary behavior. The energy, entropy, mobility metric, and nonlinear bracket are still chosen model inputs, not derived from measured microscopic UPT dynamics.

## 6. Reproducibility

    python -m unittest research.tests.test_upt21_nonlinear_poisson -v
    python research/examples/upt21_nonlinear_poisson_experiment.py

**Conclusion:** A nonlinear state-dependent reversible bracket can coexist with the constrained Onsager sector in this specific three-dimensional rank-two model. This advances mathematical consistency, not empirical validation.
