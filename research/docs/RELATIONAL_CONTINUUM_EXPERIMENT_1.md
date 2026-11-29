# OTFT Relational Continuum Experiment 1

**Author:** Pablo Salvador Cardenas  
**Branch:** research/one-time-field-foundation  
**Status:** numerical consistency study for a specified discretization; not a physical validation

## 1. Question

Does the finite multi-field graph relational energy converge to a continuum Dirichlet energy when the graph is a regular periodic lattice and its edge weights are scaled correctly?

This is deliberately narrower than claiming arbitrary graphs converge to physical space. The experiment uses a known smooth periodic continuum field, samples it on increasingly fine grids, and compares both energy and variational operator.

## 2. Established mathematical structure

For a uniform periodic grid on a one-dimensional domain of length \(L\), let \(N\) be the number of nodes and \(\Delta x=L/N\). Connect each node to its two periodic nearest neighbors with weight \(w=1/\Delta x\). The weighted graph Laplacian is \(L_N=D-W\).

For field sectors \(\phi_a\) and a symmetric sector matrix \(C\), the finite energy is
\[
E_N=\frac12\sum_{a,b}C_{ab}\phi_a^T L_N\phi_b
=\frac12\sum_{i,a,b}\frac{C_{ab}}{\Delta x}
(\phi_{a,i+1}-\phi_{a,i})(\phi_{b,i+1}-\phi_{b,i}).
\]
Indices are periodic. This is the nearest-neighbor finite-difference approximation to
\[
E=\frac12\int_0^L\sum_{a,b}C_{ab}
\partial_x\phi_a\,\partial_x\phi_b\,dx.
\]
For a bounded-below relational energy, \(C\) should be positive semidefinite; the experiment uses a symmetric positive-definite example.

The continuum variational derivative is
\[
\frac{\delta E}{\delta\phi_a(x)}
=-\sum_b C_{ab}\partial_x^2\phi_b(x)
\]
under periodic boundary conditions. The discrete strong-form operator used for comparison is
\[
(\mathcal L_N\phi)_{a,i}
=\sum_b C_{ab}
\frac{2\phi_{b,i}-\phi_{b,i-1}-\phi_{b,i+1}}{\Delta x^2}.
\]
The finite-dimensional gradient is related by
\[
\frac{\partial E_N}{\partial\phi_{a,i}}
=\Delta x\,(\mathcal L_N\phi)_{a,i}.
\]
This factor is essential: a nodal Euclidean gradient and a continuum variational derivative are not the same normalization.

## 3. Exact smooth test family

Choose
\[
\phi_a(x)=A_a\cos(kx),\qquad k=\frac{2\pi m}{L},
\]
with integer mode \(m\) below the Nyquist limit. Then
\[
E_{\rm exact}=\frac{Lk^2}{4}A^TCA,\qquad
\left(\frac{\delta E}{\delta\phi}\right)_a
=k^2\sum_b C_{ab}A_b\cos(kx).
\]
On the periodic grid, the discrete second-difference eigenvalue is
\[
\lambda_N(k)=\frac{4}{\Delta x^2}
\sin^2\left(\frac{k\Delta x}{2}\right).
\]
Therefore
\[
\frac{E_N}{E_{\rm exact}}
=\frac{\lambda_N(k)}{k^2}
=\left[\frac{\sin(k\Delta x/2)}{k\Delta x/2}\right]^2
=1-\frac{k^2\Delta x^2}{12}+O(\Delta x^4).
\]
The discrete operator has the same relative Fourier-mode factor \(\lambda_N/k^2\), so its relative error is also second order in \(\Delta x\). These rates follow analytically for this chosen periodic stencil and smooth Fourier mode; they are not a theorem for arbitrary graph sequences.

## 4. Implemented experiment

Implementation:
- \`research/one_time_field/relational_continuum.py\`
- \`research/tests/test_relational_continuum.py\`
- \`research/examples/relational_continuum_experiment.py\`

The module constructs the periodic weighted adjacency, samples multiple Fourier-mode field sectors, evaluates the graph energy using the existing relational-math implementation, computes the strong-form discrete operator, and compares both against their exact continuum expressions.

Default parameters:
- \(L=2\pi\)
- Fourier mode \(m=2\)
- amplitudes \(A=(1.0,0.6)\)
- sector coupling \(C=\begin{pmatrix}1&0.25\\0.25&1.5\end{pmatrix}\)
- node counts \(N=16,32,64,128,256\)

Tests verify lattice weights, energy scaling, operator shape, the discrete-gradient normalization, and monotone refinement of energy/operator errors. They also check invalid inputs.

## 5. What this establishes

A passing experiment establishes that:
1. the selected graph weights reproduce the intended finite-difference Dirichlet energy;
2. the multi-field graph energy approaches the exact continuum energy for the declared smooth periodic family;
3. the graph variational gradient has the expected \(\Delta x\)-weighted relation to the continuum-normalized discrete operator;
4. the energy and operator errors decrease at the expected second-order rate for this regular one-dimensional grid.

## 6. What this does not establish

It does not establish:
- convergence for irregular, random, disconnected, or arbitrary weighted graphs;
- a continuum limit in two or three spatial dimensions;
- convergence of the full nonlinear OTFT action or cosmological equations;
- that graph nodes are physical spacetime points;
- that the clock-labelled field is physical time;
- a new force, particle, or empirically distinctive prediction.

A general graph-to-manifold limit requires assumptions on graph construction, sampling density, edge-kernel scaling, boundary conditions, function-space compactness, and a convergence notion such as \(\Gamma\)- or Mosco convergence. Existing mathematical literature proves such results under explicit assumptions; those hypotheses cannot be skipped.

## 7. Next rigorous extension

The next step after this controlled benchmark is not to generalize the physical interpretation. It is to establish:
1. two-dimensional periodic lattices with anisotropy checks;
2. convergence under a declared family of nonlocal kernels;
3. stability and convergence of the coupled multi-field evolution, not just its energy;
4. boundary-condition sensitivity;
5. dimensional analysis and a mapping from graph variables to measured physical fields.

**Conclusion:** the regular-lattice test gives OTFT a concrete continuum relational-energy limit in one controlled setting. It is a consistency result for a specified discretization, not a proof of the general OTFT hypothesis.
