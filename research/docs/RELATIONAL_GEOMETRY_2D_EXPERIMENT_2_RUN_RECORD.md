# OTFT Relational Geometry Experiment 2 — Run Record

**Status:** Numerical convergence reproduced; repository CI triggered by this report commit.  
**Branch:** `research/one-time-field-foundation`  
**Scope:** Two-component fields on a periodic, flat, Euclidean 2-D square lattice.

## Question

Does the discrete relational Dirichlet energy and its graph Laplacian approach their continuum counterparts under lattice refinement, and do the chosen square-lattice results respect interchange of the two spatial mode numbers?

## Model

For two field components \(\phi_a\), symmetric coupling matrix \(C\), and periodic square grid spacing \(h=L/N\), the implemented energy is

\[
E_N=\frac12\sum_{\langle ij\rangle}\sum_{a,b}
(\phi_a(i)-\phi_a(j))C_{ab}(\phi_b(i)-\phi_b(j)).
\]

The positive discrete operator is \((C\otimes -\Delta_h)\phi\). The continuum comparison uses the prescribed plane-wave mode \((m_x,m_y)=(2,1)\), with \(L=2\pi\), amplitudes \((1,0.6)\), and
\[
C=\begin{pmatrix}1&0.25\\0.25&1.5\end{pmatrix}.
\]
The exact continuum energy for this normalization is 90.8003604900.

## Results

| Nodes per side | Relative energy error | Relative operator RMS error |
|---:|---:|---:|
| 16 | 4.2844071e-2 | 4.2844071e-2 |
| 32 | 1.0869863e-2 | 1.0869863e-2 |
| 64 | 2.7274953e-3 | 2.7274953e-3 |
| 128 | 6.825023e-4 | 6.825023e-4 |

The error decreases by approximately a factor of four each time the grid spacing is halved. This is consistent with second-order spatial convergence for this smooth Fourier mode and standard nearest-neighbor finite differences.

The discrete graph energies at \(N=16,32,64,128\) are respectively 86.9101033979, 89.8133730495, 90.5527029375, and 90.7383890382.

## Interpretation and limits

**Established mathematics used:** periodic finite-difference Laplacians, quadratic forms with symmetric coupling matrices, Fourier eigenmodes, and second-order truncation error.

**What this experiment supports:** for this specified flat-background discretization and smooth test mode, the implemented graph energy and operator exhibit the expected continuum-refinement behavior. The finite-difference implementation is internally consistent with the selected continuum comparison.

**What it does not establish:** a new physical field, dynamical spacetime, Lorentz invariance, quantum gravity, or empirical evidence for One Time Field Theory. The lattice is a numerical discretization on a prescribed Euclidean background, not an identified physical spacetime.

## Reproducibility

The implementation and unit tests are in:
- `research/one_time_field/relational_geometry_2d.py`
- `research/tests/test_relational_geometry_2d.py`
- `research/examples/relational_geometry_2d_experiment.py`

The repository workflow runs the complete research unit-test suite and the 2-D experiment under Python 3.10, 3.11, and 3.12. The numerical values above are an independent calculation reproducing the stated discretization; GitHub Actions is the authoritative repository test result for the committed branch.
