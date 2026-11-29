# UPT-22 — Jacobi Stress Test of the Naive Nonlinear Bracket

**Author:** Pablo Salvador Cardenas  
**Status:** negative mathematical result for a proposed generalization.

## Question

UPT-21 used \(L(z)=\rho(z)K\) successfully for a three-dimensional rank-two Poisson tensor. Does the same construction work for larger cycle graphs if \(\rho\) depends generically on all state coordinates?

## Test

For each oriented cycle, construct the constant skew matrix \(K\), choose a generic linear exponent \(a\cdot z\), and set \(L(z)=\exp(a\cdot z)K\). The code computes analytic derivatives \(\partial_\ell L_{ij}=a_\ell L_{ij}\) and evaluates every coordinate Jacobiator

\[
J_{ijk}=\sum_\ell
(L_{i\ell}\partial_\ell L_{jk}
+L_{j\ell}\partial_\ell L_{ki}
+L_{k\ell}\partial_\ell L_{ij}).
\]

## Expected distinction

For three-node and four-node cycles, the skew matrix has rank two, and this scalar-multiplied special case satisfies Jacobi. For odd cycles of five or more nodes, the cycle skew matrix has rank greater than two; generic coordinate dependence is not guaranteed to preserve Jacobi. The test suite treats these failures as expected outcomes, not as software defects.

## Interpretation

This is a useful boundary result: the UPT-21 nonlinear bracket cannot be promoted to arbitrary graph size by simply retaining \(L(z)=\rho(z)K\) with an arbitrary state-dependent scalar. A valid higher-dimensional construction must constrain the dependence of \(\rho\) to Casimir directions or solve the full Jacobi equations for the structure coefficients.

## Reproducibility

    python -m unittest research.tests.test_upt22_jacobi_stress -v
    python research/examples/upt22_jacobi_stress_experiment.py

No empirical physical claim follows from this algebraic stress test.
