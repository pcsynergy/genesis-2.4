"""UPT-32: dimensionless coupled-spin Landau-Lifshitz-Gilbert baseline.

Periodic nearest-neighbor Heisenberg ring in a static z-directed field.
This is a conventional model baseline, not a physical-data fit.
"""
import math


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def norm(v):
    return math.sqrt(dot(v, v))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def normalize(v):
    n = norm(v)
    if n == 0:
        raise ValueError("spin vectors must be nonzero")
    return tuple(x/n for x in v)


def initial_spins(node_count=4):
    if node_count < 3:
        raise ValueError("node_count must be at least three")
    result = []
    for i in range(node_count):
        theta = 0.35 + 0.19*i
        phi = 0.23*i
        result.append(normalize((math.sin(theta)*math.cos(phi),
                                 math.sin(theta)*math.sin(phi),
                                 math.cos(theta))))
    return tuple(result)


def effective_fields(spins, field_strength=1.0, exchange=0.2):
    n = len(spins)
    if n < 3:
        raise ValueError("at least three spins are required")
    if not math.isfinite(field_strength) or not math.isfinite(exchange):
        raise ValueError("field and exchange parameters must be finite")
    fields = []
    for i in range(n):
        left, right = spins[(i-1) % n], spins[(i+1) % n]
        fields.append((exchange*(left[0]+right[0]),
                       exchange*(left[1]+right[1]),
                       field_strength+exchange*(left[2]+right[2])))
    return tuple(fields)


def energy(spins, field_strength=1.0, exchange=0.2):
    total = 0.0
    for i, m in enumerate(spins):
        total -= field_strength*m[2]
        total -= exchange*dot(m, spins[(i+1) % len(spins)])
    return total


def velocity(spins, field_strength=1.0, exchange=0.2,
             gamma=1.0, alpha=0.2, include_precession=True):
    if gamma <= 0 or not math.isfinite(gamma):
        raise ValueError("gamma must be finite and positive")
    if alpha < 0 or not math.isfinite(alpha):
        raise ValueError("alpha must be finite and nonnegative")
    fields = effective_fields(spins, field_strength, exchange)
    scale = gamma/(1.0+alpha*alpha)
    result = []
    for m, h in zip(spins, fields):
        precession = cross(m, h)
        double_cross = cross(m, precession)
        damping = tuple(-alpha*x for x in double_cross)
        if include_precession:
            v = tuple(-scale*(p+d) for p, d in zip(precession, damping))
        else:
            v = tuple(-scale*d for d in damping)
        result.append(v)
    return tuple(result)


def _add(a, b, scale):
    return tuple(tuple(x+scale*y for x, y in zip(u, v))
                 for u, v in zip(a, b))


def _combine(y, k1, k2, k3, k4, dt):
    return tuple(tuple(x+dt*(a+2*b+2*c+d)/6
                       for x,a,b,c,d in zip(row,r1,r2,r3,r4))
                 for row,r1,r2,r3,r4 in zip(y,k1,k2,k3,k4))


def simulate(node_count=4, field_strength=1.0, exchange=0.2,
             gamma=1.0, alpha=0.2, dt=0.001, steps=1000,
             include_precession=True):
    if steps < 1 or dt <= 0 or not math.isfinite(dt):
        raise ValueError("steps and dt must be positive")
    spins = initial_spins(node_count)
    initial = spins
    e0 = energy(spins, field_strength, exchange)
    min_energy, max_energy = e0, e0
    for _ in range(steps):
        f = lambda x: velocity(x, field_strength, exchange, gamma,
                               alpha, include_precession)
        k1 = f(spins)
        k2 = f(_add(spins, k1, dt/2))
        k3 = f(_add(spins, k2, dt/2))
        k4 = f(_add(spins, k3, dt))
        spins = _combine(spins, k1, k2, k3, k4, dt)
        current = energy(spins, field_strength, exchange)
        min_energy, max_energy = min(min_energy, current), max(max_energy, current)
    return {
        "initial_spins": initial, "final_spins": spins,
        "initial_energy": e0, "final_energy": energy(spins, field_strength, exchange),
        "max_energy_increase": max(0.0, max_energy-e0),
        "energy_range_increase": max(0.0, max_energy-min_energy),
        "max_spin_norm_error": max(abs(norm(m)-1.0) for m in spins),
        "parameters": {"node_count": node_count, "field_strength": field_strength,
                       "exchange": exchange, "gamma": gamma, "alpha": alpha,
                       "dt": dt, "steps": steps,
                       "include_precession": include_precession},
    }
