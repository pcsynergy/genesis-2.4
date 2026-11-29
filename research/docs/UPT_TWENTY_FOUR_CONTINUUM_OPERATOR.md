# UPT-24 — Periodic Graph-to-Continuum Operator Refinement

**Author:** Pablo Salvador Cardenas  
**Status:** numerical consistency test for standard periodic finite differences.

## Objective

UPT-23 supplied a higher-rank Casimir-dependent Poisson construction. UPT-24 checks whether the underlying cycle graph operators approach familiar one-dimensional continuum differential operators under grid refinement.

## Discrete operators

For a periodic cycle with spacing \(h=2\pi/n\), define the oriented centered difference and positive graph Laplacian

\[
D_h f_i=\frac{f_{i+1}-f_{i-1}}{2h},\qquad
A_h f_i=\frac{2f_i-f_{i+1}-f_{i-1}}{h^2}.
\]

For the smooth periodic Fourier mode \(f(x)=\sin(kx)\), compare these against \(f'(x)=k\cos(kx)\) and \(-f''(x)=k^2\sin(kx)\).

## Refinement protocol

The experiment uses \(k=2\) and \(n=16,32,64,128\), with periodic wraparound. It reports relative discrete L2 errors and observed refinement orders.

For centered second-order differences, the expected error scales as \(O(h^2)\), so halving \(h\) should reduce the error by approximately four.

## Interpretation

Passing tests establish consistency of these standard discrete operators on a smooth periodic test mode. They do not prove convergence of the nonlinear state-dependent Poisson bracket, constrained Onsager mobility, or coupled time evolution. A full limit would require convergence of the discrete energy and entropy functionals, the Poisson structure, the mobility, solutions, and boundary/initial data in specified function spaces.

## Reproducibility

    python -m unittest research.tests.test_upt24_continuum_operator -v
    python research/examples/upt24_continuum_operator_experiment.py

**Conclusion:** The cycle's centered first derivative and graph Laplacian display second-order refinement consistency on the selected Fourier mode. This is a necessary numerical check, not a complete continuum theorem or a physical validation.
