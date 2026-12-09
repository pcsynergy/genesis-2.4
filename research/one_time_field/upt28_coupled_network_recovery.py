"""UPT-28: globally energy-constrained recovery on a coupled ring network.

The state contains (damage, recovered-coherence) coordinates at each node.
A graph-Laplacian mobility couples like coordinates across neighboring nodes;
one global quadratic-energy constraint is enforced by the UPT-20 projection.
All quantities are dimensionless phenomenological variables.
"""
import math
from research.one_time_field.upt20_constrained_onsager import (
    constrained_onsager_operator, matvec, dot,
)


def ring_species_mobility(node_count, coupling):
    if node_count < 3:
        raise ValueError("node_count must be at least three")
    if coupling < 0 or not math.isfinite(coupling):
        raise ValueError("coupling must be finite and nonnegative")
    size = 2 * node_count
    lap = [[0.0] * size for _ in range(size)]
    for species in range(2):
        ids = [2*i + species for i in range(node_count)]
        for i in range(node_count):
            a, b = ids[i], ids[(i+1) % node_count]
            lap[a][a] += 1.0
            lap[b][b] += 1.0
            lap[a][b] -= 1.0
            lap[b][a] -= 1.0
    return tuple(tuple((1.0 if i == j else 0.0) + coupling*lap[i][j]
                       for j in range(size)) for i in range(size))


def _rhs(state, target, mobility):
    energy_gradient = tuple(state)
    entropy_gradient = tuple(b-a for a, b in zip(state, target))
    M = constrained_onsager_operator(energy_gradient, mobility)
    velocity = matvec(M, entropy_gradient)
    return velocity, dot(energy_gradient, velocity), dot(entropy_gradient, velocity)


def _add_scaled(y, k, scale):
    return tuple(a + scale*b for a, b in zip(y, k))


def _rk4_step(state, target, mobility, dt):
    k1 = _rhs(state, target, mobility)[0]
    k2 = _rhs(_add_scaled(state, k1, dt/2), target, mobility)[0]
    k3 = _rhs(_add_scaled(state, k2, dt/2), target, mobility)[0]
    k4 = _rhs(_add_scaled(state, k3, dt), target, mobility)[0]
    return tuple(y + dt*(a+2*b+2*c+d)/6
                 for y,a,b,c,d in zip(state,k1,k2,k3,k4))


def _energy(z):
    return 0.5 * dot(z, z)


def _entropy(z, target):
    return -0.5 * sum((a-b)**2 for a,b in zip(z,target))


def _initial_and_target(node_count, angle_shift):
    initial, target = [], []
    for i in range(node_count):
        theta = 0.22 + 0.025*i
        initial.extend((math.cos(theta), math.sin(theta)))
        target_theta = theta + angle_shift
        target.extend((math.cos(target_theta), math.sin(target_theta)))
    return tuple(initial), tuple(target)


def simulate(node_count=4, coupling=0.35, dt=0.01, steps=1000,
             mobility_scale=1.0, target_angle_shift=0.12):
    """Integrate a coupled ring with one global energy constraint."""
    if node_count < 3 or steps < 1 or dt <= 0:
        raise ValueError("node_count >= 3, steps >= 1, and dt > 0 required")
    if mobility_scale <= 0 or not math.isfinite(mobility_scale):
        raise ValueError("mobility_scale must be finite and positive")
    if not 0 < target_angle_shift < 0.5:
        raise ValueError("target_angle_shift must lie in (0, 0.5)")
    initial, target = _initial_and_target(node_count, target_angle_shift)
    base = ring_species_mobility(node_count, coupling)
    mobility = tuple(tuple(mobility_scale*x for x in row) for row in base)
    uncoupled = tuple(tuple(mobility_scale*(1.0 if i == j else 0.0)
                            for j in range(2*node_count))
                      for i in range(2*node_count))
    initial_rhs = _rhs(initial, target, mobility)[0]
    uncoupled_rhs = _rhs(initial, target, uncoupled)[0]
    coupling_effect = math.sqrt(sum((a-b)**2 for a,b in
                                    zip(initial_rhs, uncoupled_rhs)))
    z = initial
    initial_energy = _energy(z)
    initial_entropy = _entropy(z, target)
    snapshots = {}
    for step in range(steps):
        z = _rk4_step(z, target, mobility, dt)
        if step + 1 in (1, steps//4, steps//2, steps):
            _, erate, srate = _rhs(z, target, mobility)
            snapshots[step+1] = {
                "energy": _energy(z),
                "entropy": _entropy(z, target),
                "energy_rate": erate,
                "entropy_rate": srate,
                "mean_damage": sum(z[0::2])/node_count,
                "mean_recovered_coherence": sum(z[1::2])/node_count,
            }
    final_energy = _energy(z)
    final_entropy = _entropy(z, target)
    return {
        "parameters": {"node_count": node_count, "coupling": coupling,
                       "dt": dt, "steps": steps,
                       "mobility_scale": mobility_scale,
                       "target_angle_shift": target_angle_shift},
        "initial_state": initial, "target_state": target, "final_state": z,
        "initial_energy": initial_energy, "final_energy": final_energy,
        "relative_energy_drift": abs(final_energy-initial_energy)/initial_energy,
        "initial_entropy": initial_entropy, "final_entropy": final_entropy,
        "initial_mean_damage": sum(initial[0::2])/node_count,
        "final_mean_damage": sum(z[0::2])/node_count,
        "initial_mean_recovered_coherence": sum(initial[1::2])/node_count,
        "final_mean_recovered_coherence": sum(z[1::2])/node_count,
        "coupling_effect_norm": coupling_effect,
        "snapshots": snapshots,
    }
