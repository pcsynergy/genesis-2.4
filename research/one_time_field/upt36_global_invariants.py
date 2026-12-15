"""UPT-36 invariant audit for the conventional coupled Heisenberg ring."""
from .upt32_coupled_spin_llg import dot, cross, effective_fields, energy, velocity


def total_magnetization(spins):
    return tuple(sum(m[k] for m in spins) for k in range(3))


def magnetization_squared(spins):
    return dot(total_magnetization(spins), total_magnetization(spins))


def exchange_energy(spins, exchange=0.2):
    return -exchange * sum(dot(spins[i], spins[(i + 1) % len(spins)])
                           for i in range(len(spins)))


def energy_rate_from_velocity(spins, rates, field_strength=1.0, exchange=0.2):
    return -sum(dot(h, v) for h, v in zip(
        effective_fields(spins, field_strength, exchange), rates))


def energy_rate_identity(spins, field_strength=1.0, exchange=0.2,
                         gamma=1.0, alpha=0.2):
    fields = effective_fields(spins, field_strength, exchange)
    factor = gamma * alpha / (1.0 + alpha * alpha)
    return -factor * sum(dot(cross(m, h), cross(m, h))
                         for m, h in zip(spins, fields))


def magnetization_squared_rate(spins, field_strength=1.0, exchange=0.2,
                               gamma=1.0, alpha=0.0):
    rates = velocity(spins, field_strength, exchange, gamma, alpha)
    total = total_magnetization(spins)
    total_rate = tuple(sum(v[k] for v in rates) for k in range(3))
    return 2.0 * dot(total, total_rate)


def exchange_energy_rate(spins, field_strength=1.0, exchange=0.2,
                         gamma=1.0, alpha=0.0):
    rates = velocity(spins, field_strength, exchange, gamma, alpha)
    n = len(spins)
    return -exchange * sum(
        dot(rates[i], spins[(i + 1) % n]) +
        dot(spins[i], rates[(i + 1) % n]) for i in range(n))


def audit_global_invariants(spins, field_strength=1.0, exchange=0.2,
                            gamma=1.0, alpha=0.0):
    rates = velocity(spins, field_strength, exchange, gamma, alpha)
    return {
        "energy": energy(spins, field_strength, exchange),
        "energy_rate": energy_rate_from_velocity(
            spins, rates, field_strength, exchange),
        "energy_rate_identity": energy_rate_identity(
            spins, field_strength, exchange, gamma, alpha),
        "magnetization_squared": magnetization_squared(spins),
        "magnetization_squared_rate": magnetization_squared_rate(
            spins, field_strength, exchange, gamma, alpha),
        "exchange_energy": exchange_energy(spins, exchange),
        "exchange_energy_rate": exchange_energy_rate(
            spins, field_strength, exchange, gamma, alpha),
        "parameters": {"field_strength": field_strength, "exchange": exchange,
                       "gamma": gamma, "alpha": alpha},
    }
