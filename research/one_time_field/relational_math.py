"""Finite-dimensional relational operators for OTFT/UPT research.

This is a graph-mathematics prototype, not a physical field theory.
"""
from __future__ import annotations
from math import isfinite
from typing import Sequence


def _square(values: Sequence[Sequence[float]], name: str):
    rows = tuple(tuple(float(x) for x in row) for row in values)
    if not rows or any(len(row) != len(rows) for row in rows):
        raise ValueError(f"{name} must be a nonempty square matrix")
    if any(not isfinite(x) for row in rows for x in row):
        raise ValueError(f"{name} must be finite")
    return rows


def weighted_graph_laplacian(adjacency: Sequence[Sequence[float]]):
    """Return L=D-W for a symmetric, nonnegative, loop-free graph."""
    w = _square(adjacency, "adjacency")
    n = len(w)
    for i in range(n):
        if abs(w[i][i]) > 1e-12:
            raise ValueError("adjacency diagonal must be zero")
        for j in range(n):
            if w[i][j] < 0 or abs(w[i][j] - w[j][i]) > 1e-12:
                raise ValueError("adjacency must be symmetric and nonnegative")
    return tuple(tuple((sum(w[i]) if i == j else 0.0) - w[i][j]
                       for j in range(n)) for i in range(n))


def _validate_fields(fields, n):
    result = tuple(tuple(float(x) for x in field) for field in fields)
    if not result or any(len(field) != n for field in result):
        raise ValueError("each field must have one value per graph node")
    if any(not isfinite(x) for field in result for x in field):
        raise ValueError("field values must be finite")
    return result


def _validate_sector_matrix(matrix, count):
    c = _square(matrix, "sector_coupling")
    if len(c) != count:
        raise ValueError("sector coupling dimension must match field count")
    if any(abs(c[i][j] - c[j][i]) > 1e-12
           for i in range(count) for j in range(count)):
        raise ValueError("sector coupling matrix must be symmetric")
    return c


def multi_field_relational_energy(fields, adjacency, sector_coupling):
    r"""Compute H_R = 1/2 sum_ab C_ab phi_a^T L phi_b."""
    lap = weighted_graph_laplacian(adjacency)
    values = _validate_fields(fields, len(lap))
    c = _validate_sector_matrix(sector_coupling, len(values))
    total = 0.0
    for a in range(len(values)):
        for b in range(len(values)):
            total += c[a][b] * sum(
                values[a][i] * lap[i][j] * values[b][j]
                for i in range(len(lap)) for j in range(len(lap)))
    return 0.5 * total


def multi_field_relational_gradient(fields, adjacency, sector_coupling):
    """Return the exact gradient dH_R/d(phi_a,i), for symmetric C."""
    lap = weighted_graph_laplacian(adjacency)
    values = _validate_fields(fields, len(lap))
    c = _validate_sector_matrix(sector_coupling, len(values))
    return tuple(tuple(
        sum(c[a][b] * sum(lap[i][j] * values[b][j]
                          for j in range(len(lap)))
            for b in range(len(values)))
        for i in range(len(lap))) for a in range(len(values)))


def graph_connected_components(adjacency):
    """Return connected components, treating positive weights as edges."""
    w = _square(adjacency, "adjacency")
    weighted_graph_laplacian(w)  # validate graph conventions
    unseen = set(range(len(w)))
    components = []
    while unseen:
        stack = [min(unseen)]
        unseen.remove(stack[0])
        component = []
        while stack:
            node = stack.pop()
            component.append(node)
            for neighbor, weight in enumerate(w[node]):
                if weight > 0 and neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        components.append(tuple(sorted(component)))
    return tuple(components)
