# UPT-28 — Globally Energy-Constrained Coupled-Network Recovery

**Author:** Pablo Salvador Cardenas  
**Framework:** One Time Field Theory / Unified Potential Theory  
**Status:** Analytical construction and numerical test of a dimensionless phenomenological model.

## Abstract

UPT-28 extends UPT-27 from independent two-coordinate edge states to a genuinely coupled ring network. Each node carries a damage coordinate (d_i) and a recovered-coherence coordinate (c_i). Neighboring nodes are coupled through a graph-Laplacian mobility, and a single global quadratic-energy constraint is imposed across all nodes. The experiment asks whether this coupling changes collective dynamics while preserving the energy constraint and nonnegative production of a target-directed Lyapunov functional.

## State space and graph mobility

For (Ngeq3) ring nodes, collect the state into

[
z=(d_1,c_1,d_2,c_2,ldots,d_N,c_N)^Tinmathbb R^{2N}.
]

Let (L_N) be the graph Laplacian of the cycle graph (C_N). Define a block-diagonal graph Laplacian that couples like coordinates (damage to neighboring damage, recovered-coherence to neighboring recovered-coherence):

[
mathcal L = egin{pmatrix}L_N&0\0&L_Nend{pmatrix}
]

with the displayed ordering understood as a permutation to the interleaved state vector. The mobility is

[
Gamma=mu(I+alphamathcal L),qquad mu>0,quadalphageq0.
]

Since (mathcal L) is symmetric positive semidefinite, (Gamma) is symmetric positive definite. For (alpha>0), its off-diagonal entries couple neighboring nodes. At (alpha=0), the mobility reduces to (mu I).

## One global energy constraint

Choose the global quadratic energy

[
E(z)=rac12 z^Tz,qquad e=
abla E=z.
]

A target (z_*) is selected on the same energy shell as the initial state:

[
z_*^Tz_*=z_0^Tz_0.
]

Define the target-directed Lyapunov functional

[
S(z)=-rac12(z-z_*)^T(z-z_*),qquad s=
abla S=z_*-z.
]

This is a mathematical objective for the model, not measured thermodynamic entropy.

The constrained Onsager minimization

[
min_vleft(rac12v^TGamma^{-1}v-s^Tvight)
quad	ext{subject to}quad e^Tv=0
]

gives

[
M=Gamma-rac{Gamma ee^TGamma}{e^TGamma e},
qquad
dot z=Ms.
]

Because (Gamma) is symmetric positive definite, (M) is symmetric positive semidefinite and (Me=0). Consequently,

[
oxed{rac{dE}{dt}=e^TMs=0}
]

and

[
oxed{rac{dS}{dt}=s^TMsgeq0.}
]

These are exact algebraic consequences of the declared model, provided (e
e0). Unlike UPT-27, the constraint is global: energy may be redistributed among node coordinates while the total remains fixed.

## What makes this a coupled-network test?

For (alpha>0), (Gamma) contains off-diagonal neighbor couplings. The constrained mobility therefore generates a collective velocity that is generally different from the velocity obtained by setting (alpha=0). The experiment quantifies this with

[
Delta_v=|dot z_{alpha>0}-dot z_{alpha=0}|_2
]

at the same initial state and target. A nonzero (Delta_v) demonstrates that the coupling parameter changes the model's instantaneous dynamics; it is not merely a collection of independent UPT-27 edge pairs.

The target used for the default numerical run rotates each local pair by a small common angle while preserving its local radius. This choice keeps the initial and target states positive and on the same global energy shell. The target is prescribed, not derived from microscopic physics.

## Numerical protocol and reproduced default result

- Ring size: (N=4) nodes (eight state coordinates).
- Graph coupling: (alpha=0.35).
- Mobility scale: (mu=1).
- Initial local angles: (	heta_i=0.22+0.025i) radians.
- Target local angle shift: (0.12) radians.
- Integrator: explicit fourth-order Runge–Kutta.
- Timestep: (0.01); steps: (1000).

A reference calculation gives:

| Observable | Initial | Final |
|---|---:|---:|
| Global energy (E) | 2.0000000000 | 2.000000000006 |
| Lyapunov functional (S) | -0.02876546 | approximately 0 |
| Mean damage coordinate | 0.96665195 | 0.92922796 |
| Mean recovered coordinate | 0.25456431 | 0.36844861 |

The relative energy drift is approximately (3.04\times10^{-12}). The initial coupled-versus-uncoupled velocity difference is approximately (5.92\times10^{-3}). The final state remains positive in every coordinate and approaches the specified target. These figures are numerical checks of the stated dimensionless model, not observations of a physical system.

## Tests

The automated suite checks:

1. global energy drift and instantaneous energy-rate residual;
2. nonnegative entropy-like production within numerical tolerance;
3. decreasing mean damage and increasing mean recovered coordinate;
4. symmetric graph mobility with nonzero off-diagonal entries;
5. a nonzero change in velocity when graph coupling is introduced;
6. recovery of diagonal mobility at zero coupling;
7. rejection of invalid parameters.

## Interpretation and limits

UPT-28 establishes a useful mathematical extension: a symmetric positive-definite graph mobility can couple node variables while a single Schur-complement projection enforces one global quadratic-energy constraint and preserves a nondecreasing target-distance functional.

It does **not** establish that physical damage, quantum coherence, spacetime, or fundamental fields obey this model. (d_i), (c_i), (E), and (S) are dimensionless constructs. There is no microscopic derivation, physical unit assignment, calibrated parameter set, or empirical dataset. In particular, monotonicity of the chosen (S) is built into the gradient-flow construction; it is not an independently discovered law of nature.

## Next falsifiable development

The next meaningful step is not to add more nodes by itself. It is to specify a physical candidate system, define independently measurable node and edge observables, derive the mobility and target functional from that system, and compare predictions against a decoupled or standard baseline on held-out data. Only then can the model be assessed for empirical explanatory value.

**Evidence classification:** exact finite-dimensional algebra plus numerical integration.  
**Empirically validated:** no.  
**Physical theory complete:** no.
