# UPT-36 — Coupling-Dependent Global Invariants in a Heisenberg Ring

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory  
**Status:** Analytic identities for a conventional finite-dimensional model; numerical consistency tests; no empirical validation.

## Abstract

This milestone asks whether the coupled-spin baseline has a global quantity independent of local fixed-spin-length constraints. For an isotropic nearest-neighbor Heisenberg ring in a uniform static field, the Hamiltonian is coupling-dependent and exactly conserved by undamped precession. Under Gilbert damping it is not conserved: its derivative is nonpositive and is strictly negative away from stationary configurations. The squared magnitude of total magnetization is also conserved by undamped precession for this rotationally symmetric model, but not generally under damping. The exchange-energy term alone is not conserved. These are standard consequences of the chosen Heisenberg–LLG equations, not a new physical law or evidence for UPT.

## 1. Model and conventions

For unit spins with periodic indexing, take
\[
H=-h\sum_i m_{iz}-J\sum_i\mathbf m_i\cdot\mathbf m_{i+1}.
\]
The effective field is \(\mathbf H_i^{\rm eff}=-\partial H/\partial\mathbf m_i\). The LLG equation used is
\[
\dot{\mathbf m}_i=-\frac{\gamma}{1+\alpha^2}
\left[\mathbf m_i\times\mathbf H_i^{\rm eff}
+\alpha\mathbf m_i\times(\mathbf m_i\times\mathbf H_i^{\rm eff})\right].
\]

## 2. Coupling-dependent Hamiltonian

Differentiating gives
\[
\dot H=-\sum_i\mathbf H_i^{\rm eff}\cdot\dot{\mathbf m}_i.
\]
The precession term is orthogonal to the effective field, while
\[
\mathbf H_i^{\rm eff}\cdot[\mathbf m_i\times(\mathbf m_i\times\mathbf H_i^{\rm eff})]
=-|\mathbf m_i\times\mathbf H_i^{\rm eff}|^2.
\]
Therefore
\[
\boxed{\dot H=-\frac{\gamma\alpha}{1+\alpha^2}
\sum_i|\mathbf m_i\times\mathbf H_i^{\rm eff}|^2\leq0.}
\]
For \(\alpha=0\), \(H\) is conserved. For \(\alpha>0\), it is a decreasing energy, not an invariant. The exchange coefficient \(J\) appears explicitly in \(H\) and in the effective fields. This is ordinary Hamiltonian conservation, not a new UPT law.

## 3. Total magnetization

Let \(\mathbf M=\sum_i\mathbf m_i\). For isotropic pairwise exchange, exchange torques cancel pair-by-pair in the sum. Under undamped precession in a uniform z-directed field,
\[
\dot{\mathbf M}=-\gamma h\,\mathbf M\times\hat{\mathbf z}.
\]
Hence
\[
\boxed{\frac{d}{dt}|\mathbf M|^2=0\quad(\alpha=0).}
\]
This symmetry-specific collective invariant relies on isotropic exchange and a spatially uniform field. Anisotropy, nonuniform fields, or damping can remove it.

## 4. What is not conserved

The exchange contribution \(H_{\rm ex}=-J\sum_i\mathbf m_i\cdot\mathbf m_{i+1}\) is not generally conserved separately, even when total \(H\) is conserved: energy can be exchanged with the field contribution. Total magnetization magnitude is also not generally conserved under finite Gilbert damping.

## 5. Computational audit

The implementation evaluates the energy derivative from the vector field and independently evaluates the closed-form dissipation identity. Tests cover zero and finite damping, several damping strengths, total-magnetization conservation in the precessional regime, and counterexamples to separate exchange-energy conservation and damped magnetization-norm conservation.

These calculations are finite-dimensional and dimensionless. They validate implementation against the stated equations; they do not use independently acquired measurements or establish a physical mapping for UPT-28.

## 6. Decision

**UPT-36 result:** a coupling-dependent global Hamiltonian exists and is conserved for the undamped isotropic Heisenberg ring. Under Gilbert damping it becomes monotonically dissipative rather than conserved. The squared total magnetization is another collective invariant in the undamped symmetric model. Neither result is novel physics.

This does not establish that UPT-28's phenomenological global constraint emerges from a physical system. A physical claim would require an operationally defined measured quantity, derivation from the relevant conventional equations, and a held-out prediction beyond the baseline. The next step is to test symmetry breaking: identify which collective invariants survive nonuniform fields, anisotropic exchange, and damping.
