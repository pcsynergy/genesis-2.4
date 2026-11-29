# UPT-23 — Casimir-Dependent Nonlinear Poisson Bracket

**Author:** Pablo Salvador Cardenas  
**Status:** finite-graph Poisson construction and algebraic tests.

## 1. Motivation

UPT-22 falsified the naive extension \(L(z)=\rho(z)K\) when \(\rho\) depends generically on all coordinates of higher-rank cycle brackets. UPT-23 restricts the scalar dependence to a Casimir of the constant cycle bracket.

## 2. Construction

Let \(K\) be the oriented-cycle skew matrix. Its row sums vanish, so \(K\mathbf 1=0\). Define the Casimir \(C(z)=\mathbf 1^Tz\) and

\[
\rho(z)=\exp(\alpha C(z)),\qquad L(z)=\rho(z)K.
\]

Then \(L(z)\nabla C=0\). Further,

\[
\partial_\ell L_{ij}=\alpha L_{ij}
\]

for every coordinate \(\ell\), and the Jacobiator factors through \(K\mathbf1\), hence vanishes. This supplies a sufficient state-dependent Poisson construction for every tested cycle size.

## 3. Coupled dissipative sector

Use a nonlinear quadratic energy with state-dependent gradient \(e_i=(i+1)z_i+0.1(i+1)\), entropy \(S=\sum_i z_i\), and \(\Gamma=I+\beta G\), where \(G\) is the cycle Laplacian. Derive the constrained Onsager operator

\[
M=\Gamma-\frac{\Gamma e e^T\Gamma}{e^T\Gamma e}.
\]

The full flow \(\dot z=L(z)e+M(z)\nabla S\) conserves the chosen energy and produces nonnegative entropy under the stated assumptions.

## 4. Tests

Cycle sizes 3, 4, 5, 6, 8, 10, and 12 are tested for Jacobi, Casimir degeneracy, energy degeneracy, energy conservation, positive entropy production, and activity of both sectors.

## 5. Limits

Casimir dependence is a sufficient design rule, not a proof that all admissible brackets have this form. The graph orientation and constitutive functions remain model choices. No microscopic derivation, calibrated physical dimensions, or empirical prediction is supplied.

## 6. Reproducibility

    python -m unittest research.tests.test_upt23_casimir_poisson -v
    python research/examples/upt23_casimir_poisson_experiment.py

**Conclusion:** The higher-rank Jacobi failure identified in UPT-22 can be avoided by restricting nonlinear bracket modulation to a Casimir direction. This is a constructive mathematical repair, not evidence of a physical law.
