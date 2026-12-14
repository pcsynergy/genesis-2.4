"""UPT-35: exact relation between local norm constraints and one global norm.

For N blocks x_i in R^d, fixed local radii imply a fixed global norm.
The converse is false for N >= 2: the global sphere permits norm transfer
between blocks. This module computes the corresponding tangent projectors.
"""
import math


def _validate(blocks):
    if len(blocks) < 2:
        raise ValueError("at least two blocks are required")
    d = len(blocks[0])
    if d < 1 or any(len(x) != d for x in blocks):
        raise ValueError("all blocks must have the same positive dimension")
    if not all(math.isfinite(v) for x in blocks for v in x):
        raise ValueError("all coordinates must be finite")
    if any(sum(v*v for v in x) <= 0 for x in blocks):
        raise ValueError("each block must have nonzero norm")
    return len(blocks), d


def _flatten(blocks):
    return tuple(v for block in blocks for v in block)


def _dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def _matvec(matrix, vector):
    return tuple(_dot(row, vector) for row in matrix)


def _identity(n):
    return tuple(tuple(1.0 if i == j else 0.0 for j in range(n))
                 for i in range(n))


def _projector_from_normal(normal):
    q = _dot(normal, normal)
    if q <= 0:
        raise ValueError("constraint normal must be nonzero")
    n = len(normal)
    return tuple(tuple((1.0 if i == j else 0.0) -
                       normal[i]*normal[j]/q for j in range(n))
                 for i in range(n))


def local_constraint_projector(blocks):
    """Block diagonal projector onto the product-of-spheres tangent space."""
    n, d = _validate(blocks)
    size = n*d
    rows = [[0.0]*size for _ in range(size)]
    for i, block in enumerate(blocks):
        p = _projector_from_normal(block)
        for a in range(d):
            for b in range(d):
                rows[i*d+a][i*d+b] = p[a][b]
    return tuple(tuple(row) for row in rows)


def global_constraint_projector(blocks):
    """Projector onto tangent space of the single global Euclidean sphere."""
    _validate(blocks)
    return _projector_from_normal(_flatten(blocks))


def audit_constraint_hierarchy(blocks=None):
    if blocks is None:
        blocks = ((1.0,0.0,0.0), (0.0,1.0,0.0),
                  (0.0,0.0,1.0), (-1.0,0.0,0.0))
    n, d = _validate(blocks)
    flat = _flatten(blocks)
    local = local_constraint_projector(blocks)
    global_p = global_constraint_projector(blocks)
    size = n*d
    local_trace = sum(local[i][i] for i in range(size))
    global_trace = sum(global_p[i][i] for i in range(size))

    # Radial transfer: block 0 expands and block 1 contracts so that
    # the derivative of the total squared norm is zero.
    transfer = [0.0]*size
    for k, value in enumerate(blocks[0]):
        transfer[k] = value
    for k, value in enumerate(blocks[1]):
        transfer[d+k] = -value
    transfer = tuple(transfer)
    global_tangent_residual = abs(_dot(flat, transfer))
    local_radial_rates = tuple(
        _dot(blocks[i], transfer[i*d:(i+1)*d]) for i in range(n)
    )
    global_projected_transfer = _matvec(global_p, transfer)
    local_projected_transfer = _matvec(local, transfer)
    transfer_norm = math.sqrt(_dot(transfer, transfer))
    residual_norm = math.sqrt(sum((a-b)**2 for a,b in
                                  zip(global_projected_transfer,
                                      local_projected_transfer)))
    global_energy = 0.5*_dot(flat, flat)
    return {
        "block_count": n,
        "block_dimension": d,
        "ambient_dimension": size,
        "local_manifold_dimension": n*(d-1),
        "global_sphere_dimension": size-1,
        "dimension_gap": n-1,
        "local_projector_trace": local_trace,
        "global_projector_trace": global_trace,
        "global_quadratic_energy": global_energy,
        "global_tangent_transfer_residual": global_tangent_residual,
        "local_radial_rates_for_transfer": local_radial_rates,
        "transfer_norm": transfer_norm,
        "global_vs_local_projector_transfer_gap": residual_norm,
        "local_constraints_imply_global": True,
        "global_constraint_implies_local": False,
        "interpretation": (
            "The product of fixed-radius block manifolds is a strict subset "
            "of the global sphere for two or more blocks. The global sphere "
            "allows inter-block radial transfer that local constraints forbid."
        ),
    }
