# UPT-32 — Coupled-Spin LLG Baseline

**Author:** Pablo Salvador Cardenas  
**Status:** Conventional model derivation and synthetic numerical integration; no measured data.

## Model

Consider a periodic ring of N classical unit spins \(\mathbf m_i\), a static field \(H_0\hat{\mathbf z}\), and nearest-neighbor exchange J. In dimensionless units,

\[
E=-H_0\sum_i m_{iz}-J\sum_i\mathbf m_i\cdot\mathbf m_{i+1},
\quad |\mathbf m_i|=1.
\]

The effective field is the negative energy gradient,

\[
\mathbf H_i^{\rm eff}=H_0\hat{\mathbf z}
+J(\mathbf m_{i-1}+\mathbf m_{i+1}).
\]

Each node follows the LLG equation

\[
\dot{\mathbf m}_i=-\frac{\gamma}{1+\alpha^2}
[\mathbf m_i\times\mathbf H_i^{\rm eff}
+\alpha\mathbf m_i\times(\mathbf m_i\times\mathbf H_i^{\rm eff})].
\]

## Exact structural consequences

The cross products imply \(\mathbf m_i\cdot\dot{\mathbf m}_i=0\), so each spin length is conserved. For a static effective field derived from E,

\[
\frac{dE}{dt}=-\frac{\gamma\alpha}{1+\alpha^2}
\sum_i|\mathbf m_i\times\mathbf H_i^{\rm eff}|^2\leq0.
\]

The exchange term couples node trajectories. These are properties of the conventional LLG baseline, not new UPT predictions.

## Numerical experiment

The code integrates a four-spin periodic ring with RK4 and reports energy change and maximum spin-length error. It is a dimensionless synthetic calculation. It does not model a specified material, include thermal noise, infer material parameters, or use independently acquired data.

## Comparison boundary

The conventional network has three components per spin and one local sphere constraint per node. UPT-28 has two phenomenological coordinates per node and a single global quadratic constraint. No direct identification is justified. UPT-32 establishes a concrete conventional baseline against which a proposed reduced model can be tested.

**Decision:** conventional coupled-spin baseline implemented. No empirical validation or equivalence with UPT-28 is claimed.
