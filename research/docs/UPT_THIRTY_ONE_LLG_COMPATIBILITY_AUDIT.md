# UPT-31 — Landau–Lifshitz–Gilbert Compatibility Audit

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory  
**Status:** Analytical structural comparison and numerical identity checks; no physical dataset acquired.

## Abstract

UPT-28 defines a dimensionless network flow with a global quadratic constraint and a symmetric positive-semidefinite projected mobility. UPT-31 compares that structure with the established Landau–Lifshitz–Gilbert (LLG) equation for a unit magnetization vector in a prescribed effective magnetic field. LLG preserves magnetization magnitude and, for positive damping, decreases Zeeman energy. It also contains a precessional component absent from the current UPT-28 flow. The comparison therefore supports a limited structural analogy, not an equivalence or physical realization of UPT.

## 1. Established baseline: LLG

For a unit magnetization vector \(\mathbf m\), prescribed effective field \(\mathbf H\), dimensionless damping parameter \(\alpha\geq0\), and positive gyromagnetic scale \(\gamma\), use the convention

\[
\frac{d\mathbf m}{dt}
=-\frac{\gamma}{1+\alpha^2}
\left[\mathbf m\times\mathbf H+
\alpha\,\mathbf m\times(\mathbf m\times\mathbf H)\right].
\]

The first term is precessional; the second is dissipative. The audit treats \(\mathbf H\) as constant. Real magnetic materials require calibrated units, material parameters, and an appropriate effective field, which may include anisotropy, applied field, and exchange contributions.

### 1.1 Magnitude conservation

Since both cross-product terms are perpendicular to \(\mathbf m\),

\[
\frac{d}{dt}\frac{|\mathbf m|^2}{2}
=\mathbf m\cdot\dot{\mathbf m}=0.
\]

Thus the unit-length constraint is an exact property of this LLG equation, not a numerical observation.

### 1.2 Zeeman-energy dissipation

For constant field, define the dimensionless Zeeman energy

\[
E_Z=-\mathbf H\cdot\mathbf m.
\]

The precessional term contributes zero to \(dE_Z/dt\). Using
\(\mathbf m\times(\mathbf m\times\mathbf H)
=\mathbf m(\mathbf m\cdot\mathbf H)-\mathbf H\),

\[
\frac{dE_Z}{dt}
=-\frac{\gamma\alpha}{1+\alpha^2}
|\mathbf m\times\mathbf H|^2\leq0.
\]

For \(\alpha>0\), energy decreases except at collinear stationary states. At \(\alpha=0\), the dynamics are purely precessional and Zeeman energy is conserved.

### 1.3 Precession-to-damping ratio

For a non-collinear state, the magnitudes of the two unscaled cross-product terms are both \(|\mathbf m\times\mathbf H|\), with the damping term multiplied by \(\alpha\). Therefore

\[
\frac{|\dot{\mathbf m}_{\rm prec}|}
{|\dot{\mathbf m}_{\rm damp}|}=\frac{1}{\alpha}.
\]

Large \(\alpha\) suppresses precession relative to damping. It does not establish that a separate model has the same state variables, mobility, coupling, or timescale.

## 2. Comparison with UPT-28

UPT-28 evolves \(2N\) phenomenological coordinates \(z\) with

\[
E_{\rm UPT}=\frac12 z^Tz,\qquad
\dot z=M(z)(z_*-z),
\]

where the projected mobility is symmetric positive semidefinite and satisfies

\[
M(z)z=0.
\]

Consequently,

\[
\frac{dE_{\rm UPT}}{dt}=z^T\dot z=0,
\]

while the target-distance functional

\[
S_*=-\frac12|z-z_*|^2
\]

has nonnegative production under the stated construction.

The spin comparison has genuine points of contact: a fixed-radius state constraint and a monotone target-alignment functional. For a unit spin and a fixed unit field direction \(\hat{\mathbf H}\),

\[
\frac12|\mathbf m-\hat{\mathbf H}|^2
=1-\mathbf m\cdot\hat{\mathbf H}.
\]

Thus alignment can be represented by decreasing squared distance to the field direction while preserving spin magnitude.

However, the following differences prevent an exact identification with the current UPT-28 model:

1. **State dimension:** UPT-28 uses two coordinates per node; a classical spin has three components per node.
2. **Local versus global constraints:** LLG preserves each spin magnitude separately. UPT-28 imposes one global quadratic constraint; these are not the same constraint manifold.
3. **Symmetric versus skew structure:** UPT-28's mobility is symmetric positive semidefinite. LLG contains a precessional contribution that is not a pure symmetric gradient flow.
4. **Different invariant/monotone functional:** UPT-28 conserves its quadratic norm. LLG dissipates field-dependent Zeeman energy when damping is positive. The spin-length constraint is conserved, but it is not the Zeeman energy.
5. **Network coupling:** A real spin network has an effective field determined by the applied field, anisotropy, and inter-spin interactions. A single-spin prescribed-field calculation does not establish the graph mobility assumed in UPT-28.

## 3. Numerical audit

The accompanying implementation evaluates the LLG vector field and checks its exact instantaneous identities for a non-collinear unit spin. The damping sweep uses \(\alpha=0.01,0.1,1,10,100\), for which the predicted precession-to-damping ratios are respectively \(100,10,1,0.1,0.01\).

These calculations are algebraic/numerical consistency checks of the standard equation. They are not measurements, a fit to magnetic data, or evidence for UPT.

## 4. Decision

**Classification: conditional structural analogy, not equivalence.**

A high-damping LLG regime may provide a future comparison with target-directed constrained relaxation. A valid network test would still require independently measured spin vectors, a calibrated effective-field model, a specified coupling graph, and a derived mapping that respects each local spin-length constraint. A reduced-coordinate UPT model would need to account for or experimentally suppress the out-of-plane/precessional degree of freedom; it cannot simply discard that term.

The present result is therefore a useful compatibility boundary: LLG supplies an established example of constrained state evolution with dissipation, but the present UPT-28 equations do not yet reproduce full LLG dynamics. No empirical validation is claimed.

## 5. Next falsifiable milestone

UPT-32 should examine a coupled-spin model with explicit exchange interactions and compare its full vector dynamics against (a) LLG with calibrated parameters and (b) a preregistered UPT reduction. The comparison must test local spin-length conservation, total energy or the appropriate driven/damped balance law, precessional phase, and held-out node trajectories. If the proposed reduction cannot preserve these observables within measurement uncertainty, that reduction should be rejected.
