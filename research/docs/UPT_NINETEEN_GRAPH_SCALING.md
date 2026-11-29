# UPT-19 — Graph Size, Topology, and Scaling

**Author:** Pablo Salvador Cardenas  
**Status:** finite-dimensional numerical/algebraic study; no physical derivation.

## Question

Do the UPT-18 projected reversible and dissipative operators retain their declared structural properties as the graph grows and its topology changes?

## Construction

For each graph, let (G=D-A) be its unweighted graph Laplacian and let (K) be the skew matrix induced by a chosen orientation of each edge. With declared gradients (e=(1,0,\ldots,0,-1)^T) and (s=(1,1,0,\ldots,0)^T), define

\[
P_v=I-\frac{vv^T}{v^Tv},\qquad M=P_eGP_e,\qquad L=P_sKP_s.
\]

The finite cases include paths and cycles with (n=3,4,6,8,12,16), and complete graphs with (n=4,6,8). The cycle scaling probe additionally evaluates (n=8,16,32,64).

## Structural expectations

Because (G\) is a graph Laplacian, it is positive semidefinite. Orthogonal projection preserves positive semidefiniteness, so (M\) is positive semidefinite. Since (K^T=-K), (L^T=-L). The projections impose (Me=0) and (Ls=0). Consequently, for (dot z=Le+Ms),

\[
\dot E=e^T\dot z=0,\qquad
\dot S=s^T\dot z=s^TMs\geq0.
\]

These are algebraic consequences of the construction, not independent discoveries about nature.

## Findings and interpretation

The experiment checks the degeneracy residuals, symmetry residuals, nonnegative friction quadratic form on coordinate basis vectors, sector activity, energy rate, and entropy rate for every finite case. It also computes a periodic-cycle Fourier-mode Rayleigh quotient. For the lowest nonzero mode of an unweighted (n)-cycle, the continuum-inspired quantity (n^2\lambda_1) approaches (4\pi^2), consistent with the standard finite-difference scaling of the one-dimensional Laplacian.

The topology comparison is important: paths, cycles, and complete graphs produce different operator activity magnitudes even though the projected algebraic identities persist. The numerical values depend on the chosen orientation, gradients, and unweighted graph convention; they are not universal constants.

## Limitations

1. The degeneracy constraints are imposed by orthogonal projections rather than derived from microscopic UPT dynamics.
2. The gradients are fixed test vectors, not solutions of a derived constitutive theory.
3. The cycle Fourier probe checks one known graph-Laplacian scaling relation; it is not a convergence proof for the full coupled GENERIC dynamics.
4. No calibrated physical units, measured data, relativistic covariance, or empirical prediction is supplied by this experiment.
5. A rigorous continuum limit would require a specified sequence of embedded graphs, interpolation maps, operator domains, boundary conditions, and a convergence theorem (for example, an appropriate form of spectral or variational convergence).

## Reproducibility

    python -m unittest research.tests.test_upt19_graph_scaling -v
    python research/examples/upt19_graph_scaling_experiment.py

**Conclusion:** UPT-19 supports finite-graph structural consistency across the tested sizes and topologies. It identifies topology-dependent sector strength and a familiar cycle-Laplacian scaling trend. It does not yet derive the GENERIC operators from UPT microphysics or establish a physical continuum theory.
