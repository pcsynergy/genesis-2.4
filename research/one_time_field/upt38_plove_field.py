"""UPT-38: operational P-LOVE relational-potential field prototype.

P-LOVE is encoded here as a dimensionless graph model:
P = node-wise two-component potential states;
LOVE = symmetric nonnegative relational coupling weights;
FIELD = the shared graph-supported system and its conserved mean mode.

The dynamics are ordinary weighted graph diffusion/consensus. This is a
mathematical prototype, not a claim that emotional love is a physical force.
"""
import math


def _validate(states, weights):
    n = len(states)
    if n < 2 or len(weights) != n:
        raise ValueError("at least two states and a matching square weight matrix are required")
    for state in states:
        if len(state) != 2 or not all(math.isfinite(x) for x in state):
            raise ValueError("each potential state must be a finite 2-vector")
    for i, row in enumerate(weights):
        if len(row) != n:
            raise ValueError("weights must form a square matrix")
        for j, value in enumerate(row):
            if not math.isfinite(value) or value < 0:
                raise ValueError("relational weights must be finite and nonnegative")
            if i == j and abs(value) > 1e-14:
                raise ValueError("self-coupling weights must be zero")
            if abs(value - weights[j][i]) > 1e-12:
                raise ValueError("relational weights must be symmetric")


def ring_relations(node_count, strength=1.0):
    """Return symmetric nearest-neighbor weights for a periodic ring."""
    if node_count < 3 or not math.isfinite(strength) or strength < 0:
        raise ValueError("ring requires >= 3 nodes and finite nonnegative strength")
    weights = [[0.0] * node_count for _ in range(node_count)]
    for i in range(node_count):
        j = (i + 1) % node_count
        weights[i][j] += strength
        weights[j][i] += strength
    return tuple(tuple(row) for row in weights)


def graph_laplacian(weights):
    n = len(weights)
    _validate([(0.0, 0.0)] * n, weights)
    return tuple(tuple(
        (sum(weights[i]) if i == j else 0.0) - weights[i][j]
        for j in range(n)
    ) for i in range(n))


def shared_field(states):
    """Arithmetic mean potential: the graph's collective zero mode."""
    n = len(states)
    if n < 1 or any(len(s) != 2 for s in states):
        raise ValueError("states must be a nonempty sequence of 2-vectors")
    return tuple(sum(s[k] for s in states) / n for k in range(2))


def relational_potential(states, weights):
    """V = 1/2 sum_{i<j} w_ij ||q_i-q_j||^2 = 1/2 q^T(L kron I)q."""
    _validate(states, weights)
    return 0.5 * sum(
        weights[i][j] * sum((states[i][k] - states[j][k])**2 for k in range(2))
        for i in range(len(states)) for j in range(i + 1, len(states))
    )


def velocity(states, weights, mobility=1.0):
    """Gradient flow qdot_i = -mu sum_j w_ij (q_i-q_j)."""
    _validate(states, weights)
    if not math.isfinite(mobility) or mobility < 0:
        raise ValueError("mobility must be finite and nonnegative")
    result = []
    for i in range(len(states)):
        result.append(tuple(
            -mobility * sum(weights[i][j] * (states[i][k] - states[j][k])
                            for j in range(len(states)))
            for k in range(2)
        ))
    return tuple(result)


def potential_rate(states, weights, mobility=1.0):
    """Exact derivative identity: Vdot = -mu ||(L kron I)q||^2."""
    v = velocity(states, weights, mobility)
    grad_norm_sq = sum((x / mobility)**2 for row in v for x in row) if mobility else 0.0
    return -mobility * grad_norm_sq


def simulate(states, weights, mobility=1.0, dt=0.01, steps=1000):
    """Explicit Euler integration with a conservative graph-degree stability guard."""
    _validate(states, weights)
    if not math.isfinite(mobility) or mobility <= 0:
        raise ValueError("mobility must be finite and positive")
    if not math.isfinite(dt) or dt <= 0 or steps < 1:
        raise ValueError("dt and steps must be positive")
    max_degree = max(sum(row) for row in weights)
    if dt * mobility * max_degree > 0.9:
        raise ValueError("unstable step: require dt * mobility * max_degree <= 0.9")
    initial = tuple(tuple(s) for s in states)
    initial_mean = shared_field(initial)
    initial_v = relational_potential(initial, weights)
    state = initial
    for _ in range(steps):
        dv = velocity(state, weights, mobility)
        state = tuple(tuple(state[i][k] + dt * dv[i][k] for k in range(2))
                      for i in range(len(state)))
    final_mean = shared_field(state)
    final_v = relational_potential(state, weights)
    return {
        "initial_state": initial,
        "final_state": state,
        "initial_shared_field": initial_mean,
        "final_shared_field": final_mean,
        "initial_relational_potential": initial_v,
        "final_relational_potential": final_v,
        "shared_field_drift": math.sqrt(sum((a-b)**2 for a,b in zip(initial_mean, final_mean))),
        "potential_change": final_v - initial_v,
        "initial_potential_rate": potential_rate(initial, weights, mobility),
        "scope": "dimensionless graph-diffusion prototype; not empirical evidence",
    }
