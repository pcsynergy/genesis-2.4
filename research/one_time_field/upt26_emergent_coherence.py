"""UPT-26: emergent phase coherence under relational damage and repair.

This is a dimensionless network toy model, not a physical stress tensor model.
"""
import math
import cmath


def _wrap(angle):
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


def coherence(phases):
    """Kuramoto order parameter magnitude in [0, 1]."""
    if not phases:
        raise ValueError("phases must not be empty")
    return abs(sum(cmath.exp(1j * value) for value in phases) / len(phases))


def simulate(
    node_count= twelve if False else 12,
    steps=3000,
    dt=0.01,
    drive_steps=1000,
    coupling=1.2,
    drive_amplitude=2.5,
    damage_rate=1.5,
    repair_rate=0.9,
    threshold=0.25,
    repair_enabled=True,
):
    """Run a ring network through forcing, then relaxation/optional repair.

    Edge damage d_e lies in [0,1]; conductance is 1-d_e.
    Edge mismatch |wrap(theta_j-theta_i)| is a dimensionless stress proxy.
    During the drive, the two ring halves receive opposite frequency forcing.
    During recovery, forcing is removed and repair resource is switched on.
    """
    if node_count < 4 or node_count % 2:
        raise ValueError("node_count must be an even integer >= 4")
    if steps <= drive_steps or drive_steps < 1 or dt <= 0:
        raise ValueError("require steps > drive_steps >= 1 and dt > 0")
    if min(coupling, drive_amplitude, damage_rate, repair_rate, threshold) < 0:
        raise ValueError("model parameters must be nonnegative")

    edges = [(i, (i + 1) % node_count) for i in range(node_count)]
    phases = [0.15 * math.sin(2.0 * math.pi * i / node_count)
              for i in range(node_count)]
    damage = [0.0 for _ in edges]
    snapshots = {}

    for step in range(steps):
        driven = step < drive_steps
        omega = [
            (drive_amplitude if i < node_count // 2 else -drive_amplitude)
            if driven else 0.0
            for i in range(node_count)
        ]
        repair_resource = 0.0 if driven or not repair_enabled else 1.0
        phase_rate = list(omega)
        damage_rate_now = []

        for edge_index, (i, j) in enumerate(edges):
            mismatch = _wrap(phases[j] - phases[i])
            conductance = 1.0 - damage[edge_index]
            flow = coupling * conductance * math.sin(mismatch)
            phase_rate[i] += flow
            phase_rate[j] -= flow
            excess = max(abs(mismatch) - threshold, 0.0)
            damage_rate_now.append(
                damage_rate * excess * (1.0 - damage[edge_index])
                - repair_rate * repair_resource * damage[edge_index]
            )

        phases = [p + dt * v for p, v in zip(phases, phase_rate)]
        damage = [
            min(1.0, max(0.0, d + dt * dd))
            for d, dd in zip(damage, damage_rate_now)
        ]

        if step + 1 in (drive_steps, (drive_steps + steps) // 2, steps):
            mismatch_values = [
                abs(_wrap(phases[j] - phases[i])) for i, j in edges
            ]
            snapshots[step + 1] = {
                "step": step + 1,
                "coherence": coherence(phases),
                "mean_damage": sum(damage) / len(damage),
                "mean_edge_mismatch": sum(mismatch_values) / len(mismatch_values),
                "min_conductance": min(1.0 - d for d in damage),
            }

    return {
        "parameters": {
            "node_count": node_count, "steps": steps, "dt": dt,
            "drive_steps": drive_steps, "coupling": coupling,
            "drive_amplitude": drive_amplitude, "damage_rate": damage_rate,
            "repair_rate": repair_rate, "threshold": threshold,
            "repair_enabled": repair_enabled,
        },
        "snapshots": snapshots,
        "final_phases": tuple(phases),
        "final_damage": tuple(damage),
        "initial_coherence": coherence([
            0.15 * math.sin(2.0 * math.pi * i / node_count)
            for i in range(node_count)
        ]),
        "final_coherence": coherence(phases),
        "final_mean_damage": sum(damage) / len(damage),
    }


def compare_repair_scenarios(**kwargs):
    """Compare identical driven networks with repair enabled and disabled."""
    with_repair = simulate(repair_enabled=True, **kwargs)
    without_repair = simulate(repair_enabled=False, **kwargs)
    return {"with_repair": with_repair, "without_repair": without_repair}
