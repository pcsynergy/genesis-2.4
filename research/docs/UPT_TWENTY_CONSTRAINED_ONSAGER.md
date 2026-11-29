# UPT-20 — Constrained Onsager Derivation on Relational Graphs

**Author:** Pablo Salvador Cardenas  
**Status:** finite-dimensional variational derivation; reversible sector remains a structural ansatz.

## 1. Objective

UPT-18 imposed the energy-degeneracy condition by projecting a graph Laplacian. UPT-20 replaces that projection recipe with a constrained Onsager variational problem and checks its Karush–Kuhn–Tucker (KKT) stationarity equations.

## 2. Dissipative derivation

Let \(z\in\mathbb R^n\), with energy gradient \(e=\nabla E\), entropy gradient \(s=\nabla S\), and symmetric positive-definite mobility \(\Gamma\). Select the instantaneous velocity by minimizing

\[
\mathcal R(v)=\frac12 v^T\Gamma^{-1}v-s^Tv
\quad\text{subject to}\quad e^Tv=0.
\]

The constraint restricts dissipative motion to the tangent space of constant energy. The Lagrangian is

\[
\mathcal L(v,\lambda)=\frac12v^T\Gamma^{-1}v-s^Tv+\lambda e^Tv.
\]

Stationarity gives \(\Gamma^{-1}v-s+\lambda e=0\), so

\[
v=\Gamma(s-\lambda e),\qquad
\lambda=\frac{e^T\Gamma s}{e^T\Gamma e}.
\]

Therefore

\[
v=M s,\qquad
M=\Gamma-\frac{\Gamma e e^T\Gamma}{e^T\Gamma e}.
\]

This is a Schur-complement constrained mobility, not an arbitrary orthogonal projection. It is symmetric positive semidefinite, satisfies \(Me=0\), and gives \(s^TMs\geq0\). The tests check the KKT stationarity residual directly.

## 3. Graph and reversible sector

For an unweighted periodic cycle, the code constructs its graph Laplacian \(G\) and sets \(\Gamma=I+\alpha G\), with \(\alpha\geq0\), which is positive definite. It uses an oriented-cycle skew matrix \(K\), whose row sums vanish, and chooses \(s=\mathbf 1\). Hence \(K s=0\) is a cycle-generator Casimir identity. The combined finite model is

\[
\dot z=K e+M s.
\]

The skew identity gives \(e^TKe=0\); the Onsager constraint gives \(e^TMs=0\); and the Casimir gives \(s^TKe=0\). Thus energy is conserved and entropy is nondecreasing for this chosen model.

## 4. Results to be established by the executable tests

The test suite covers cycle sizes 3, 4, 5, 8, and 12, checking energy conservation, positive entropy production, degeneracy residuals, skew/symmetric structure, sector activity, rejection of non-positive-definite mobility, and the KKT stationarity residual.

## 5. Interpretation and limits

This is a genuine variational derivation of the dissipative mobility **given** the declared quadratic dissipation metric \(\Gamma\), entropy gradient, and instantaneous constant-energy constraint. It does not derive those inputs from microscopic UPT dynamics. The reversible sector is an oriented-cycle ansatz; a full Poisson structure for nonlinear state-dependent brackets would additionally require the Jacobi identity. No physical units, measured parameters, relativistic causal structure, or empirical prediction is established.

## 6. Reproducibility

    python -m unittest research.tests.test_upt20_constrained_onsager -v
    python research/examples/upt20_constrained_onsager_experiment.py

**Interim conclusion:** UPT now has a principled constrained-Onsager route to its dissipative sector. The next decision point is whether a nonlinear, state-dependent reversible bracket can be derived and pass Jacobi and conservation tests without hand-imposed projection.
