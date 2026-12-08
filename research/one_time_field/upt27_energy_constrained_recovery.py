"""UPT-27: energy-constrained Onsager recovery of relational integrity.

Each edge is represented by a two-coordinate state (damage, recovered
coherence). A fixed-radius energy surface and a target-directed entropy
functional generate recovery through the UPT-20 constrained mobility.
This remains a dimensionless phenomenological model.
"""
import math
from research.one_time_field.upt20_constrained_onsager import (
    constrained_onsager_operator, matvec, dot,
)


def _rhs(state, target, mobility_scale=1.0):
    """Projected entropy gradient with exact instantaneous energy constraint."""
    d, c = state
    energy_gradient = (d, c)
    entropy_gradient = (target[0] - d, target[1] - c)
    gamma = ((mobility_scale, 0.0), (0.0, mobility_scale))
    M = constrained_onsager_operator(energy_gradient, gamma)
    velocity = matvec(M, entropy_gradient)
    return velocity, dot(energy_gradient, velocity), dot(entropy_gradient, velocity)


def _add_scaled(y, k, scale):
    return tuple(a + scale*b for a, b in zip(y, k))


def _rk4_step(state, target, dt, mobility_scale):
    k1 = _rhs(state, target, mobility_scale)[0]
    k2 = _rhs(_add_scaled(state, k1, dt/2), target, mobility_scale)[0]
    k3 = _rhs(_add_scaled(state, k2, dt/2), target, mobility_scale)[0]
    k4 = _rhs(_add_scaled(state, k3, dt), target, mobility_scale)[0]
    return tuple(
        y + dt*(a + 2*b + 2*c + d)/6
        for y, a, b, c, d in zip(state, k1, k2, k3, k4)
    )


def _energy(state):
    return 0.5*dot(state, state)


def _entropy(state, target):
    return -0.5*sum((x-y)**2 for x, y in zip(state, target))


def simulate(edge_count=8, dt=0.01, steps=2000, mobility_scale=1.0,
             target_angle_shift=0.5):
    """Evolve independent edge states along constant-energy recovery arcs.

    Initial state for edge i is (cos(theta_i), sin(theta_i)); target state
    lies on the same unit-energy-radius circle at theta_i + shift.
    Damage d is expected to fall and recovered coherence c to rise.
    """
    if edge_count < 1 or steps < 1 or dt <= 0:
        raise ValueError("edge_count, steps, and dt must be positive")
    if mobility_scale <= 0 or not math.isfinite(mobility_scale):
        raise ValueError("mobility_scale must be finite and positive")
    if not 0 < target_angle_shift < 0.8:
        raise ValueError("target_angle_shift must lie in (0, 0.8) radians")

    states = []
    targets = []
    for i in range(edge_count):
        theta = 0.2 + 0.04*i
        target_theta = theta + target_angle_shift
        states.append((math.cos(theta), math.sin(theta)))
        targets.append((math.cos(target_theta), math.sin(target_theta)))

    initial_states = tuple(states)
    initial_energy = tuple(_energy(s) for s in states)
    initial_entropy = tuple(_entropy(s, t) for s, t in zip(states, targets))
    snapshots = {}

    for step in range(steps):
        states = [
            _rk4_step(s, t, dt, mobility_scale)
            for s, t in zip(states, targets)
        ]
        if step + 1 in (1, steps//4, steps//2, steps):
            energy_rates = []
            entropy_rates = []
            for s, t in zip(states, targets):
                _, erate, srate = _rhs(s, t, mobility_scale)
                energy_rates.append(erate)
                entropy_rates.append(srate)
            snapshots[step+1] = {
                "mean_damage": sum(s[0] for s in states)/edge_count,
                "mean_recovered_coherence": sum(s[1] for s in states)/edge_count,
                "mean_entropy": sum(_entropy(s,t) for s,t in zip(states,targets))/edge_count,
                "max_abs_energy_rate": max(abs(x) for x in energy_rates),
                "min_entropy_rate": min(entropy_rates),
                "max_relative_energy_drift": max(
                    abs(_energy(s)-e)/e for s,e in zip(states,initial_energy)
                ),
            }

    final_energy = tuple(_energy(s) for s in states)
    final_entropy = tuple(_entropy(s,t) for s,t in zip(states,targets))
    return {
        "parameters": {
            "edge_count": edge_count, "dt": dt, "steps": steps,
            "mobility_scale": mobility_scale,
            "target_angle_shift": target_angle_shift,
        },
        "initial_states": initial_states,
        "targets": tuple(targets),
        "final_states": tuple(states),
        "initial_mean_damage": sum(s[0] for s in initial_states)/edge_count,
        "final_mean_damage": sum(s[0] for s in states)/edge_count,
        "initial_mean_recovered_coherence": sum(s[1] for s in initial_states)/edge_count,
        "final_mean_recovered_coherence": sum(s[1] for s in states)/edge_count,
        "initial_mean_entropy": sum(initial_entropy)/edge_count,
        "final_mean_entropy": sum(final_entropy)/edge_count,
        "max_relative_energy_drift": max(
            abs(f-i)/i for f,i in zip(final_energy,initial_energy)
        ),
        "snapshots": snapshots,
    }
