# OTFT Relational Geometry Experiment 4: Prescribed 3-D Conformal Background

**Status:** numerical/mathematical consistency experiment; not an empirical test of OTFT.

## Setup

Use a periodic cubic 3-torus with
\[
g_{ij}=e^{2\sigma}\delta_{ij},\qquad
\sigma=\epsilon\cos x\cos y\cos z
\]
where coordinates are scaled to the periodic domain. For a scalar field in three spatial dimensions,
\[
\Delta_g f=e^{-2\sigma}(\Delta f+\nabla\sigma\cdot\nabla f),
\qquad
R=e^{-2\sigma}(-4\Delta\sigma-2|\nabla\sigma|^2).
\]
These are standard conformal-transformation identities in dimension three. The refinement reference includes the physical wave-number factor \\(2\\pi/L\\) in derivatives of the prescribed conformal profile, so the analytic comparison remains dimensionally consistent when the torus side length is varied.

For multiple scalar sectors, the prototype applies a symmetric sector-coupling matrix to the scalar Laplace–Beltrami operators. The discretized Dirichlet energy uses the three-dimensional conformal weight: \(\sqrt{g}g^{ij}=e^{\sigma}\delta^{ij}\). Unlike the special two-dimensional case, the conformal factor does not cancel.

## Numerical checks

The experiment checks positive diagonal metric entries, the flat limit, vanishing curvature for \(\epsilon=0\), nontrivial curvature for nonzero \(\epsilon\), constant-field null modes, positive energy for the supplied positive-definite coupling matrix, and refinement of the discrete Laplace–Beltrami operator against the analytic Fourier-mode expression.

## Interpretation and limitations

A successful refinement study supports the correctness and convergence of this particular finite-difference implementation for a prescribed smooth metric and test fields. It does not derive the metric from OTFT, establish a gravitational field equation, prove Lorentz covariance in curved spacetime, or provide an observationally distinctive prediction. The sector coupling is a model choice. Positive energy is only guaranteed when the coupling matrix is positive definite; symmetry alone is insufficient.

## Reproduction

Run:
`python -m unittest research.tests.test_relational_geometry_3d -v`

`python research/examples/relational_geometry_3d_experiment.py`
