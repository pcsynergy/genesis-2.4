"""Periodic graph-to-continuum limit for multi-sector relational energy.

The experiment uses a uniform 1-D periodic lattice with nearest-neighbor
weights 1/dx. It tests convergence to a continuum Dirichlet energy for smooth
sampled fields. It is a controlled discretization study, not evidence that
physical spacetime is a graph or that OTFT is empirically validated.
"""
from __future__ import annotations

from math import cos, isfinite, pi, sqrt
from typing import Sequence

from research.one_time_field.relational_math import (
    multi_field_relational_energy,
)


def periodic_lattice(node_count: int, length: float):
    """Return the weighted adjacency of a periodic 1-D lattice; w=1/dx."""
    if not isinstance(node_count, int) or node_count < 8:
        raise ValueError("node_count must be an integer >= 8")
    if not isfinite(length) or length <= 0:
        raise ValueError("length must be finite and positive")
    dx = length / node_count
    adjacency = [[0.0] * node_count for _ in range(node_count)]
    weight = 1.0 / dx
    for i in range(node_count):
        j = (i + 1) % node_count
        adjacency[i][j] = weight
        adjacency[j][i] = weight
    return tuple(tuple(row) for row in adjacency), dx


def _validate_coupling(coupling: Sequence[Sequence[float]]):
    matrix = tuple(tuple(float(v) for v in row) for row in coupling)
    if not matrix or any(len(row) != len(matrix) for row in matrix):
        raise ValueError("coupling must be a nonempty square matrix")
    if any(not isfinite(v) for row in matrix for v in row):
        raise ValueError("coupling entries must be finite")
    if any(abs(matrix[i][j] - matrix[j][i]) > 1e-12
           for i in range(len(matrix)) for j in range(len(matrix))):
        raise ValueError("coupling must be symmetric")
    return matrix


def sampled_fourier_fields(
    node_count: int,
    length: float,
    amplitudes: Sequence[float],
    mode: int = 2,
):
    """Sample phi_a(x)=A_a cos(2*pi*mode*x/length) on a periodic grid."""
    if not isinstance(mode, int) or mode < 1 or 2 * mode >= node_count:
        raise ValueError("mode must be positive and below the Nyquist limit")
    amps = tuple(float(a) for a in amplitudes)
    if not amps or any(not isfinite(a) for a in amps):
        raise ValueError("amplitudes must be nonempty and finite")
    return tuple(
        tuple(a * cos(2*pi*mode*i/node_count) for i in range(node_count))
        for a in amps
    )


def continuum_relational_energy(
    amplitudes: Sequence[float],
    coupling: Sequence[Sequence[float]],
    length: float,
    mode: int = 2,
):
    r"""Exact E=1/2 integral sum_ab C_ab phi'_a phi'_b dx for cosine modes."""
    c = _validate_coupling(coupling)
    amps = tuple(float(a) for a in amplitudes)
    if len(amps) != len(c) or any(not isfinite(a) for a in amps):
        raise ValueError("amplitudes must be finite and match coupling dimension")
    if not isfinite(length) or length <= 0 or not isinstance(mode, int) or mode < 1:
        raise ValueError("length and mode must be positive")
    wave_number = 2*pi*mode/length
    quadratic = sum(amps[a]*c[a][b]*amps[b]
                    for a in range(len(amps)) for b in range(len(amps)))
    return 0.25 * length * wave_number**2 * quadratic


def discrete_relational_operator(fields, coupling, length):
    """Return the strong-form discrete operator C_ab*(-Delta_h)phi_b."""
    c = _validate_coupling(coupling)
    values = tuple(tuple(float(v) for v in field) for field in fields)
    if len(values) != len(c) or not values or not values[0]:
        raise ValueError("field count must match coupling dimension")
    n = len(values[0])
    if any(len(field) != n for field in values):
        raise ValueError("all fields must have equal node count")
    if any(not isfinite(v) for field in values for v in field):
        raise ValueError("field values must be finite")
    if not isfinite(length) or length <= 0:
        raise ValueError("length must be finite and positive")
    dx = length / n
    laplacian_fields = tuple(tuple(
        (2*field[i] - field[(i-1) % n] - field[(i+1) % n]) / dx**2
        for i in range(n)) for field in values)
    return tuple(tuple(
        sum(c[a][b] * laplacian_fields[b][i] for b in range(len(values)))
        for i in range(n)) for a in range(len(values)))


def continuum_relational_refinement(
    counts=(16, 32, 64, 128, 256),
    length=2*pi,
    amplitudes=(1.0, 0.6),
    coupling=((1.0, 0.25), (0.25, 1.5)),
    mode=2,
):
    """Compare graph energy and discrete operator with exact smooth limits."""
    c = _validate_coupling(coupling)
    amps = tuple(float(a) for a in amplitudes)
    if len(amps) != len(c):
        raise ValueError("amplitude count must match coupling dimension")
    exact_energy = continuum_relational_energy(amps, c, length, mode)
    k = 2*pi*mode/length
    rows = []
    for n in counts:
        adjacency, dx = periodic_lattice(n, length)
        fields = sampled_fourier_fields(n, length, amps, mode)
        graph_energy = multi_field_relational_energy(fields, adjacency, c)
        discrete_operator = discrete_relational_operator(fields, c, length)
        exact_operator = tuple(tuple(
            sum(c[a][b] * k**2 * fields[b][i] for b in range(len(amps)))
            for i in range(n)) for a in range(len(amps)))
        error = sqrt(sum(
            (discrete_operator[a][i] - exact_operator[a][i])**2
            for a in range(len(amps)) for i in range(n)
        ) / (len(amps)*n))
        exact_norm = sqrt(sum(v*v for field in exact_operator for v in field)
                          / (len(amps)*n))
        rows.append({
            "nodes": n,
            "dx": dx,
            "graph_energy": graph_energy,
            "continuum_energy": exact_energy,
            "relative_energy_error": abs(graph_energy-exact_energy)/max(abs(exact_energy), 1e-30),
            "operator_rms_error": error,
            "relative_operator_error": error/max(exact_norm, 1e-30),
        })
    return rows
