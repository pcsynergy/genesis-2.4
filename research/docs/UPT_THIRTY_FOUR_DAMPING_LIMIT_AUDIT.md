# UPT-34 — Quantitative High-Damping Limit Audit

**Author:** Pablo Salvador Cardenas  
**Status:** Exact vector-field comparison and dimensionless numerical audit; no measured data.

## Question

When does the damping-only local constrained-gradient field approximate full LLG dynamics?

For a spin in an effective field, full LLG decomposes into orthogonal tangent components:

\[
\dot{\mathbf m}_{\rm prec}
=-\frac{\gamma}{1+\alpha^2}\mathbf m\times\mathbf H,
\qquad
\dot{\mathbf m}_{\rm damp}
=\frac{\gamma\alpha}{1+\alpha^2}P_{\mathbf m}\mathbf H.
\]

Because \(\mathbf m\times\mathbf H\) is orthogonal to \(P_{\mathbf m}\mathbf H\) and both have magnitude \(|\mathbf m\times\mathbf H|\),

\[
\frac{|\dot{\mathbf m}_{\rm prec}|}
{|\dot{\mathbf m}_{\rm damp}|}=\frac{1}{\alpha}.
\]

The angle between the full velocity and the damping-only direction is

\[
\theta_{\rm err}=\arctan(1/\alpha).
\]

Thus the reduced direction approaches the full LLG direction as \(\alpha\to\infty\), with error of order \(1/\alpha\). This is a controlled asymptotic statement about vector fields at the same state. It does not alone guarantee uniformly close long-time trajectories, especially near stationary points or when timescales are rescaled.

## Executed sweep

The implementation evaluates the full and damping-only network vector fields at the same four-spin initial state for \(\alpha=0.1,0.5,1,2,10,100\). It reports precession/damping norm ratio, residual/full norm ratio, and the analytical direction error. Unit tests check the inverse-alpha law and monotonic reduction of directional error.

## Interpretation and limits

- The exact high-damping reduction is the local product-of-spheres gradient flow derived in UPT-33.
- The result does not recover UPT-28's single global quadratic constraint.
- At finite damping, precession remains and the reduced dynamics are not exactly equivalent to LLG.
- No experimental material, calibrated parameter set, or independent measurement series is used.
- Close instantaneous vector fields do not automatically imply close trajectories over arbitrarily long intervals.

## Decision

**UPT-34 result:** the dissipative reduction is an asymptotically directionally valid approximation to LLG in the high-damping limit, with precession-to-damping ratio exactly \(1/\alpha\). This is a property of the standard LLG equation and does not establish new physical content for UPT.

**Next falsifiable step:** use independently measured coupled-spin trajectories and compare the full calibrated LLG model with a preregistered reduced model on held-out times and nodes. A UPT claim requires a measurable prediction not already contained in the LLG baseline.


CI coverage: UPT-34 tests and the reproducible sweep are included in the research workflow.
