# OTFT Unified Relational Mathematics — Formal Specification 1.0

**Author:** Pablo Salvador Cardenas  
**Project:** GENESIS 2.4 / One Time Field research foundation  
**Branch:** research/one-time-field-foundation  
**Status:** formal mathematical model proposal; not an empirically established physical theory

## Abstract

This specification gives One Time Field Theory (OTFT), within the broader Unified Potential Theory (UPT) architecture, a unified finite-dimensional relational formulation. Multiple field sectors are components of one configuration vector over a common weighted graph. A graph Laplacian encodes relations among nodes; a symmetric sector-coupling matrix encodes relations among field types. A common action can govern the coupled configuration. This is compatible with the existing graph, variational, continuum, and scalar-clock research modules. It does not assert that a graph is spacetime, that the clock scalar is physical time, or that all physical interactions have been unified.

## 1. Mathematical status

- **Established mathematics:** standard definitions and theorems under stated hypotheses.
- **OTFT model choice:** a proposed structure using established mathematics.
- **Physical hypothesis:** an interpretation about nature requiring independent mapping and tests.

UPT's ontological Potential, a model's admissible configuration space, and a potential-energy functional remain distinct.

## 2. Relational configuration space

Let V={1,...,n} be a finite node set and A={1,...,s} a set of field sectors. For each sector a, define a real-valued state phi_a:V -> R. The complete configuration is

\[
q=(\phi_1,\ldots,\phi_s)\in\mathcal Q
=\prod_{a=1}^{s}\mathbb R^n\cong\mathbb R^{sn}.
\]

Sectors may represent scalar, clock-labelled scalar, phase, or finite tensor-component variables. They are distinct degrees of freedom, not automatically distinct fundamental substances.

Admissibility constraints define
\[
\mathcal Q_{\rm adm}=\{q:c_\alpha(q)=0,\quad g_\beta(q)\leq0\}.
\]
This is the model-level configuration-space representation used in the UPT specification. Regular equality constraints may locally define a submanifold; inequalities may create boundaries or stratified regions.

## 3. Relations among nodes: graph Laplacian

**Established definition.** Let W=(w_ij) be a symmetric nonnegative adjacency matrix with w_ii=0. Set D_ij=delta_ij sum_k w_ik and L_R=D-W. Then L_R is symmetric and positive semidefinite because
\[
x^T L_R x=\frac12\sum_{i,j}w_{ij}(x_i-x_j)^2\geq0.
\]
Also L_R 1=0. The multiplicity of its zero eigenvalue equals the number of connected components. If the graph is connected,
\[
\ker L_R=\operatorname{span}\{\mathbf1\}.
\]

**Interpretation boundary.** The constant vector is a common/uniform mode. Calling it a mathematical representation of “One” is an OTFT interpretation, not proof of ontological monism or a single physical substance. A disconnected graph has one independent constant mode per component.

## 4. Relations among field sectors

**OTFT model choice.** Let C=(C_ab) be a real symmetric s-by-s sector-coupling matrix. Define
\[
\boxed{H_R(q)=\frac12\sum_{a,b=1}^{s}C_{ab}\phi_a^T L_R\phi_b
=\frac12q^T(C\otimes L_R)q.}
\]
Here L_R describes node-to-node relations and C describes sector-to-sector relations. For symmetric C,
\[
\nabla_{\phi_a}H_R=\sum_b C_{ab}L_R\phi_b.
\]
If C is positive semidefinite, then C tensor-product L_R is positive semidefinite and H_R is nonnegative. Symmetry alone does not guarantee boundedness; positivity or stabilizing terms must be checked for each model. Off-diagonal C_ab encode cross-sector coupling; setting them to zero removes that coupling.

## 5. Unified dynamics from one action

Let M be a constant symmetric positive-definite kinetic matrix and V_loc(q) a declared local/self-interaction potential. Consider
\[
S[q]=\int_{\lambda_0}^{\lambda_1}
\left[\frac12\dot q^T M\dot q-V_{\rm loc}(q)-H_R(q)\right]d\lambda.
\]
Here lambda is a declared evolution parameter. Fixed-endpoint variation gives
\[
\boxed{M\ddot q+\nabla V_{\rm loc}(q)+(C\otimes L_R)q=0.}
\]
This is the finite-dimensional conservative model associated with this action, not a universal OTFT law.

For equality constraints c(q)=0, introduce multipliers xi:
\[
M\ddot q+\nabla V_{\rm loc}+(C\otimes L_R)q+J_c(q)^T\xi=0,\quad c(q)=0.
\]
Constraint consistency and multiplier solvability require separate regularity analysis.

For time-independent model ingredients, the unconstrained autonomous model has conserved Hamiltonian
\[
E=\frac12\dot q^TM\dot q+V_{\rm loc}(q)+H_R(q).
\]
This is standard Noether/time-translation structure for the specified Lagrangian, not a new OTFT-specific conservation law.

## 6. The One / Both / Many / All mapping

| UPT/OTFT term | Formal representation | What it does not establish |
|---|---|---|
| Potential | Admissible configuration space Q_adm | Ontological Potential as a physical entity |
| One | One stacked configuration, common action, connected-graph uniform mode | That all fields are identical |
| Both | Distinguishable sectors and nonzero C_ab | A new physical force |
| Many | Multiple nodes, sectors, and modes | That the finite graph is the universe |
| All | The complete declared model and constraints | A complete theory of nature |
| Becoming | A solution trajectory q(lambda) | That physical time is derived |
| Renewed Potential | A changed admissible set after a specified transition | Creation of possibility from nothing |

This mapping makes the sequence operational within a model while keeping mathematical representation distinct from metaphysical interpretation.

## 7. Relational time is a separate hypothesis

In this research branch, T denotes a scalar field or clock-labelled model coordinate. It is not identified with spacetime coordinate time, proper time, or a measured clock reading.

A candidate operational clock map is
\[
\tau(\lambda)=\tau_0+\int_{\lambda_0}^{\lambda}
r(q(s),\dot q(s);\vartheta)\,ds,\qquad r>0.
\]
This defines a monotonically increasing model clock. It does not derive r, establish clock universality, or prove agreement with relativistic proper time. Calibration and reparameterization behavior must be specified before interpreting tau as physical time.

## 8. Symmetry and equivalence

Simultaneously permuting node labels in W and every field vector leaves H_R invariant. This is relabelling covariance, not automatically a physical symmetry. A quotient Q/G is appropriate only when transformations represent genuine representational redundancy or all physical observables are constant on each orbit. A physical global symmetry and gauge redundancy are not interchangeable.

## 9. Relationship to the existing research branch

- UPT foundation and configuration-space documents distinguish ontological Potential, admissible configurations, and model energy.
- UPT-3 through UPT-5 provide graph-coupled examples.
- UPT-6 supplies continuum and Noether probes.
- UPT-10 is a separate dissipative Onsager/Rayleighian model; it must not be conflated with the conservative action here.
- UPT-11 constructs one periodic continuum gradient-flow limit. It does not prove every graph model has that limit.
- OTFT Lorentz, stress-energy, 3+1D, FLRW, and cosmological modules remain separate field-theory contexts; this finite graph specification does not alter their equations.

A graph Laplacian is not a spacetime metric or covariant derivative. A continuum limit requires a graph sequence, weight/coupling scaling, convergence analysis, and boundary conditions.

## 10. Implementation and verification

The module research/one_time_field/relational_math.py implements:
- weighted graph Laplacian construction;
- multi-field relational energy H_R;
- its analytic gradient;
- connected-component analysis.

Tests check Laplacian symmetry and zero row sums, equivalence with the edge-difference energy, the uniform common-mode null direction, gradients against centered finite differences, node-relabeling invariance, connected components, and invalid-input rejection.

These tests establish algebraic and implementation consistency for finite examples. They do not establish physical validity, continuum convergence, stability of every coupled action, or a distinctive empirical prediction.

## 11. Candidate hypotheses and falsifiability

The following are proposed research hypotheses, not established physical laws:

1. **Relational completeness:** for a specified physical system, relational operators may predict observables more completely than isolated field variables.
2. **Relational clock:** a calibrated relational functional may correspond to an operational clock observable beyond mere trajectory reparameterization.
3. **Unified interaction:** a common relational operator and action may reproduce multiple sectors and measured couplings with fewer independent assumptions than competing models.

Testing requires physical degrees of freedom, dimensions for q/M/C/W/V_loc, a covariant or continuum formulation, hyperbolicity and stability analysis, known-theory limits, measurable observables, and a quantitative deviation from a declared baseline before fitting data.

Reproducing standard graph diffusion, Noether identities, or Einstein-scalar dynamics is a consistency result, not a novel empirical prediction.

## 12. Conclusion

The unified relational model places multiple distinguishable field sectors in one configuration space, connects their degrees of freedom through a graph relational operator, and permits their coupled evolution to follow from one declared action. “One” is represented as a unified mathematical description without erasing the distinctions represented by “Both” and “Many.”

**Foundational mathematical statement:** A unified system is a structured whole whose components remain distinguishable and whose dynamics depend on explicitly defined relations among them.

**Attribution:** Pablo Salvador Cardenas.


## 13. Controlled continuum extension

The finite graph energy has a controlled continuum counterpart on a regular periodic one-dimensional lattice. The separate implementation and numerical study are documented in [OTFT Relational Continuum Experiment 1](RELATIONAL_CONTINUUM_EXPERIMENT_1.md).

For a uniform grid with spacing \(\Delta x=L/N\), nearest-neighbor edge weights \(1/\Delta x\), and periodic boundary conditions, the discrete multi-sector energy is
\[
E_N=\frac12\sum_{a,b}C_{ab}\phi_a^T L_N\phi_b
\]
and approximates
\[
E=\frac12\int_0^L\sum_{a,b}C_{ab}
\partial_x\phi_a\,\partial_x\phi_b\,dx.
\]
Its continuum variational derivative is
\[
\frac{\delta E}{\delta\phi_a}
=-\sum_b C_{ab}\partial_x^2\phi_b.
\]
For sampled Fourier modes, the regular-grid stencil has relative factor
\[
\frac{4\sin^2(k\Delta x/2)}{k^2\Delta x^2}
=1+O(\Delta x^2),
\]
so this particular scheme exhibits second-order energy and operator convergence. This is a consistency result for a periodic uniform lattice and smooth modes. It is not a general graph-to-manifold convergence theorem and does not establish a physical spacetime interpretation.
