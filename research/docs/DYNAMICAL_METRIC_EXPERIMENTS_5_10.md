# OTFT/UPT Experiments 5–10: Dynamical Conformal Metric Toy Model

**Author:** Pablo Salvador Cardenas  
**Status:** numerical investigation of a specified Euclidean scalar model; not an empirical test of OTFT.

## Scope and model

Experiments 5–10 ask a narrower question than “does spacetime emerge?”: in a controlled model, can a scalar field configuration source a nontrivial conformal geometry variable when that variable is varied rather than prescribed?

On a periodic cubic three-torus, take a dimensionless conformal variable \(\sigma\) and a prescribed matter-sector scalar \(\phi\). The trial energy is
\[
E[\sigma,\phi]=\sum_x\left[
\frac{\kappa}{2}|D\sigma|^2+
\frac{m^2}{2}\sigma^2+\frac{\lambda}{4}\sigma^4+
\frac{g}{2}e^\sigma |D\phi|^2\right].
\]
Here finite differences are periodic, \(\kappa>0\), \(m^2>0\), \(\lambda\geq0\), and \(g\geq0\). This is a deliberately minimal static Euclidean ansatz. Its Euler–Lagrange equation is
\[
-\kappa\Delta\sigma+m^2\sigma+\lambda\sigma^3+
\frac{g}{2}e^\sigma|D\phi|^2=0.
\]
The implementation minimizes this discrete energy by backtracking gradient descent and reports the final gradient residual. The corresponding spatial metric may be interpreted as \(g_{ij}=e^{2\sigma}\delta_{ij}\), but no Einstein–Hilbert term, lapse, shift, Lorentzian signature, or dynamical gravitational degrees of freedom are included.

## Experiments

1. **Experiment 5 — metric response:** solve for \(\sigma\) from a nonconstant Fourier-mode field. A nonzero solution demonstrates source response within this chosen energy.
2. **Experiment 6 — coupling sweep:** vary \(g\) and measure mean absolute \(\sigma\), testing whether the response tracks the interaction strength.
3. **Experiment 7 — grid refinement:** repeat on several periodic grid sizes and record the residual and iteration count. This is a solver/refinement diagnostic, not a proof of continuum convergence.
4. **Experiment 8 — initial-state stability:** solve from zero and a small perturbed initial geometry, then compare final solutions and energies. Agreement is evidence for a common numerical minimum in this tested basin only.
5. **Experiment 9 — fixed versus relaxed geometry:** compare the energy at \(\sigma=0\) with the minimized energy. The variational minimum should not exceed the initial fixed-background energy.
6. **Experiment 10 — parameter sensitivity:** sweep stiffness \(\kappa\) and mass parameter \(m^2\), exposing how strongly the response depends on model choices.

## Interpretation

The model is bounded below for the stated parameter signs: the quartic and mass terms stabilize \(\sigma\), the gradient term is nonnegative, and the matter coupling term is nonnegative. A nonzero source generally drives \(\sigma\) negative because the derivative of \(e^\sigma\) is positive. This is a property of the selected ansatz, not a universal prediction of OTFT.

A successful run establishes only that the discretized variational problem has been solved to the reported tolerance for the tested configurations. Grid-size comparisons do not by themselves establish a continuum limit. Initial-state agreement does not rule out other minima or phases.

## What remains unestablished

- No derivation of the Einstein field equations or a replacement gravitational law.
- No Lorentz covariance or causal propagation: the model is static and Euclidean.
- No demonstrated connection between \(\sigma\) and measured spacetime geometry.
- No parameter fit to lensing, gravitational waves, planetary ephemerides, CMB, or large-scale structure.
- No empirical evidence that the OTFT/UPT ontology is physically realized.

## Reproduction

\`\`\`bash
python -m unittest research.tests.test_dynamical_metric -v
python research/examples/dynamical_metric_experiments_5_10.py
\`\`\`
