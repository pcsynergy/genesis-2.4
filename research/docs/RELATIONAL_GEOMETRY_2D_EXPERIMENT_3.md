# OTFT Relational Geometry Experiment 3: Curved Two-Dimensional Background

**Author:** Pablo Salvador Cardenas  
**Status:** Prescribed-metric numerical consistency experiment

## Research question

Can the relational field operator be extended from a flat Euclidean background to a curved spatial geometry while keeping the metric measure, scalar energy, and Laplace–Beltrami operator consistent?

## Geometry

Take a periodic two-torus with prescribed conformal metric
\[
g_{ij}(x,y)=e^{2\sigma(x,y)}\delta_{ij},\qquad
\sigma=\epsilon\cos(2\pi x/L)\cos(2\pi y/L).
\]
Its Gaussian curvature is
\[
K=-e^{-2\sigma}(\partial_x^2+\partial_y^2)\sigma.
\]
For scalar fields in exactly two spatial dimensions,
\[
\sqrt{|g|}\,g^{ij}=\delta^{ij},\qquad
\Delta_g f=e^{-2\sigma}\Delta_E f.
\]
This conformal cancellation is special to dimension two: the scalar Dirichlet energy is independent of this conformal factor, even though the scalar Laplace–Beltrami operator and Gaussian curvature are not.

## Relational sector energy

For multiple scalar sectors with constant symmetric coupling matrix C,
\[
E[\phi]=\frac12\int d^2x\sqrt{|g|}\,g^{ij}
C_{ab}(\partial_i\phi_a)(\partial_j\phi_b).
\]
The Euler–Lagrange operator is \(-C_{ab}\Delta_g\phi_b\). The code uses periodic central differences for \(\Delta_E\), multiplies by \(e^{-2\sigma}\), and calculates curvature from the same discrete conformal factor.

## Parameters and checks

- L = 2 pi; epsilon = 0.2
- amplitudes (1.0, 0.6)
- C = [[1.0, 0.25], [0.25, 1.5]]
- Fourier mode (2,1); periodic grid N = 16, 32, 64, 128
- verify positive metric; nonzero local curvature and near-zero mean curvature; conformal energy cancellation; zero Laplacian for constants; second-order convergence of the curved operator.

## Interpretation

**Established mathematics:** two-dimensional conformal metric identities, Gaussian curvature formula, scalar Laplace–Beltrami operator, periodic finite-difference approximations, and the Gauss–Bonnet constraint on a torus.

**OTFT model choice:** scalar sectors couple through a shared symmetric matrix C and their spatial variation is encoded relationally.

**Not demonstrated:** that the metric arises from the fields, that the metric is dynamical, that this model is Lorentz covariant, that it reproduces Einstein gravity, or that it yields a new empirical prediction. This is a prescribed curved-background test.

## Important dimensional result

In two dimensions the conformal factor cancels from the scalar Dirichlet energy density. Curvature-sensitive energy claims cannot be inferred from this functional alone. Curvature appears in \(\Delta_g\), K, and observables with additional geometric couplings; such terms must be stated and tested explicitly.

## Reproducibility

Run: `python research/examples/curved_relational_geometry_experiment.py`

Tests: `python -m unittest research.tests.test_curved_relational_geometry -v`

Passing tests verify this implementation against its specified mathematical target; they do not constitute empirical validation of One Time Field Theory.
