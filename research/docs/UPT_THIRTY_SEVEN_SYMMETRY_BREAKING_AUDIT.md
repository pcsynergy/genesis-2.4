# UPT-37 — Symmetry-Breaking Audit of Collective Spin Invariants

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory  
**Status:** Exact finite-dimensional model identities and synthetic numerical checks; no empirical validation.

## Abstract

UPT-37 tests which collective quantities survive when the symmetry assumptions of the isotropic Heisenberg ring are relaxed. The model permits site-dependent static fields and edge-dependent 3-by-3 exchange tensors. For any such time-independent conservative energy, undamped precession conserves the full Hamiltonian, while Gilbert damping makes it nonincreasing. The local spin lengths remain instantaneously fixed. By contrast, the squared total magnetization is not generally conserved under nonuniform fields or anisotropic exchange. These results identify symmetry conditions for collective invariants; they do not establish a new physical law.

## 1. Generalized finite network

For periodic spins \(\mathbf m_i\), site fields \(\mathbf h_i\), and edge tensors \(J_i\), define
\[
H=-\sum_i\mathbf h_i\cdot\mathbf m_i
-\sum_i\mathbf m_i^T J_i\mathbf m_{i+1}.
\]
The effective field is
\[
\mathbf H_i^{\rm eff}=\mathbf h_i+J_{i-1}^T\mathbf m_{i-1}+J_i\mathbf m_{i+1}.
\]
The LLG vector field is
\[
\dot{\mathbf m}_i=-\frac{\gamma}{1+\alpha^2}
[\mathbf m_i\times\mathbf H_i^{\rm eff}
+\alpha\mathbf m_i\times(\mathbf m_i\times\mathbf H_i^{\rm eff})].
\]

## 2. Energy identity

For a time-independent Hamiltonian,
\[
\dot H=-\sum_i\mathbf H_i^{\rm eff}\cdot\dot{\mathbf m}_i
=-\frac{\gamma\alpha}{1+\alpha^2}
\sum_i|\mathbf m_i\times\mathbf H_i^{\rm eff}|^2\leq0.
\]
Thus the full energy remains conserved at zero damping even after spatial or exchange symmetry is broken. With damping, it decreases. This is a general property of the chosen LLG dynamics, not a UPT-specific discovery.

## 3. Local spin lengths

The vector field is perpendicular to each \(\mathbf m_i\), so
\[
\frac{d}{dt}|\mathbf m_i|^2=2\mathbf m_i\cdot\dot{\mathbf m}_i=0.
\]
These local constraints survive all tested static fields and exchange tensors.

## 4. Collective magnetization

Let \(\mathbf M=\sum_i\mathbf m_i\). Its squared magnitude obeys
\[
\frac{d}{dt}|\mathbf M|^2=2\mathbf M\cdot\sum_i\dot{\mathbf m}_i.
\]
For isotropic exchange and a uniform field, pairwise exchange torques cancel and the field rotates \(\mathbf M\) rigidly, preserving its magnitude. Nonuniform fields or anisotropic exchange generally remove that cancellation. Damping can also break the conservation.

## 5. Computational protocol

The implementation compares four cases: symmetric undamped; nonuniform-field undamped; anisotropic-exchange undamped; and symmetric damped. It evaluates the energy rate directly from the vector field and independently from the closed-form dissipation identity. It also measures the instantaneous total-magnetization-squared rate and local spin-norm rates.

All values are dimensionless synthetic evaluations. No independently acquired data, material parameters, or experimental system is used.

## 6. Decision

**UPT-37 result:** the full Hamiltonian is robust under symmetry breaking for undamped conservative dynamics, and becomes dissipative under Gilbert damping. Local spin-length constraints remain. The collective magnetization-norm invariant is symmetry-dependent and is generally lost under nonuniform fields or anisotropic exchange.

This narrows the search for a genuinely new global invariant: it must be derived from a specified symmetry or additional dynamical structure, not inferred merely from coupling. The next milestone should test whether any candidate invariant remains independent after accounting for the full Hamiltonian, local spin lengths, and symmetry generators.
