# UPT-42 — Five Tests of Scalar-Driven FLRW Backreaction

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory; P-LOVE scalar-clock sector  
**Status:** Numerical consistency study of an established homogeneous Einstein-scalar system. Synthetic calculations only; no observational dataset or new gravitational law is claimed.

## Abstract

This study executes five computational tests on the repository's homogeneous, spatially flat FLRW scalar-field model. The tests examine (1) time-dependent scalar fields and the corresponding Friedmann metric response, (2) sensitivity to the relational coupling parameter, (3) fourth-order Runge–Kutta timestep refinement, (4) regularity under nearby initial-condition changes, and (5) the difference between self-consistent geometry and a fixed-Hubble-background comparator. The model uses the conventional Friedmann and scalar-field equations. These tests assess implementation consistency and numerical behavior; they do not demonstrate that spacetime emerges from fields, validate P-LOVE empirically, or establish new physics.

## 1. Equations and scope

For a spatially flat FLRW metric with signature ((-+++)),
[
ds^2=-dt^2+a(t)^2dmathbf{x}^2,qquad H=dot a/a,
]
the homogeneous scalar sector supplies energy density (ho) and pressure (p). The evolution system uses
[
3M_{m Pl}^2H^2=ho,qquad
dot H=-rac{ho+p}{2M_{m Pl}^2},qquad
dot a=aH,
]
alongside the scalar equations
[
ddotphi+3Hdotphi+m_phi^2phi
-gT f'(phi)=0,
]
[
Z(ddot T+3Hdot T)+m_T^2T-gf(phi)=0.
]
Here (f(phi)=phi^2/[2(1+phi^2)]), and (Z>0). The code initializes (H) from the Friedmann constraint and subsequently evolves it with the acceleration equation, allowing constraint drift to be measured rather than hidden by algebraic reconstruction.

The equations are standard classical scalar-field cosmology for the selected potential and coupling. The P-LOVE labels are interpretive: potential is represented by scalar state, relational coupling by the interaction term, and field by the shared spacetime system. “LOVE” is not a separate physical force in this model.

## 2. Five-test protocol

1. **Time-varying field / metric response.** Evolve nonstationary homogeneous scalar initial data. Check that the fields and Hubble parameter change, the scale factor stays positive, and the Friedmann constraint residual remains bounded. This is homogeneous time evolution, not spatially inhomogeneous metric emergence.
2. **Coupling sensitivity.** Compare otherwise identical runs with the configured nonzero coupling and with (g=0). A changed trajectory demonstrates parameter sensitivity in this model, not a measured interaction.
3. **Grid refinement.** Compare final states at 100 and 200 steps against a 1,600-step reference. Require the medium-grid maximum state error to decrease and to be less than 40% of the coarse-grid error. This is a finite numerical convergence check, not a proof of continuum convergence.
4. **Initial-condition robustness.** Perturb the initial scalar amplitudes in three nearby configurations. Check finite evolution, positive scale factor, and bounded Friedmann residual. This is a local numerical regularity check, not a global stability theorem.
5. **Dynamic versus fixed geometry.** Compare the self-consistent solution with a fixed-H background using the same initial Hubble value. In the comparator, scalar fields evolve with constant H while (a=e^{H_0t}). A difference quantifies the effect of allowing H and a to respond dynamically in this chosen setup; it does not establish a new geometric mechanism.

## 3. Numerical configuration and interpretation

The test fixture uses dimensionless/natural-unit parameters (m_phi=0.55), (Z=1.1), (m_T^2=0.65), and (g=0.035), with ((phi,T,dotphi,dot T)=(0.42,0.24,0.11,0.07)), (a_0=1), and duration 1.0. The numerical integrator is fixed-step classical RK4. These values are illustrative and are not fitted to cosmological observations.

The automated test suite reports pass/fail for each criterion. It does not perform Bayesian parameter inference, compare to CMB/BAO/SNe data, test perturbation spectra, or estimate observational uncertainty. Any reported convergence or sensitivity is conditional on the chosen equations, parameters, and finite integration interval.

## 4. Results and falsifiability boundaries

A passing result means the implementation satisfies the five stated numerical checks at the selected tolerances. It does not show that a new field exists, that a scalar clock is physical, that the coupling is present in nature, or that the model outperforms (Lambda)CDM or conventional scalar-field cosmology.

A meaningful empirical test would require a fully specified covariant action, stable perturbation equations, a parameter-identification plan, independent observational data, uncertainty propagation, and held-out comparison against established baselines. Inhomogeneous metric response would require solving the appropriate Einstein-scalar constraints and evolution equations rather than extrapolating from a homogeneous FLRW model.

## 5. Conclusion

UPT-42 turns five proposed checks into reproducible tests of the existing homogeneous scalar-FLRW implementation. Their proper scientific conclusion is limited: they can establish numerical consistency, parameter sensitivity, local regularity, and a difference between fixed-background and self-consistent homogeneous evolution for this model. They cannot establish emergent spacetime or empirical validity. The next research step is a perturbation-level or fully inhomogeneous Einstein-scalar calculation with constraint monitoring and observationally grounded parameter tests.
