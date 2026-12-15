"""UPT-37: symmetry-breaking audit for finite coupled-spin LLG networks."""
import math
from .upt32_coupled_spin_llg import dot, cross, norm


def _validate(spins, fields, couplings):
    n = len(spins)
    if n < 3 or len(fields) != n or len(couplings) != n:
        raise ValueError("spins, fields, and edge couplings must have equal length >= 3")
    for m in spins:
        if len(m) != 3 or not all(math.isfinite(x) for x in m) or norm(m) == 0:
            raise ValueError("each spin must be a finite nonzero 3-vector")
    for h in fields:
        if len(h) != 3 or not all(math.isfinite(x) for x in h):
            raise ValueError("each field must be a finite 3-vector")
    for matrix in couplings:
        if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
            raise ValueError("each exchange tensor must be 3 by 3")
        if not all(math.isfinite(x) for row in matrix for x in row):
            raise ValueError("exchange tensors must be finite")


def _matvec(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(3)) for i in range(3))


def _transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def _add(*vectors):
    return tuple(sum(v[k] for v in vectors) for k in range(3))


def initial_spins(n=5):
    result = []
    for i in range(n):
        theta, phi = 0.31 + 0.17*i, 0.29*i
        v = (math.sin(theta)*math.cos(phi), math.sin(theta)*math.sin(phi),
             math.cos(theta))
        result.append(tuple(x/norm(v) for x in v))
    return tuple(result)


def isotropic_couplings(n, strength=0.3):
    return tuple(tuple(tuple(strength if i == j else 0.0 for j in range(3))
                       for i in range(3)) for _ in range(n))


def uniform_fields(n, strength=1.0):
    return tuple((0.0, 0.0, strength) for _ in range(n))


def effective_fields(spins, fields=None, couplings=None):
    n = len(spins)
    fields = uniform_fields(n) if fields is None else fields
    couplings = isotropic_couplings(n) if couplings is None else couplings
    _validate(spins, fields, couplings)
    result = []
    for i in range(n):
        left_edge = couplings[(i-1) % n]
        right_edge = couplings[i]
        left = _matvec(_transpose(left_edge), spins[(i-1) % n])
        right = _matvec(right_edge, spins[(i+1) % n])
        result.append(_add(fields[i], left, right))
    return tuple(result)


def energy(spins, fields=None, couplings=None):
    n = len(spins)
    fields = uniform_fields(n) if fields is None else fields
    couplings = isotropic_couplings(n) if couplings is None else couplings
    _validate(spins, fields, couplings)
    return -sum(dot(h, m) for h, m in zip(fields, spins)) - sum(
        dot(spins[i], _matvec(couplings[i], spins[(i+1) % n]))
        for i in range(n)
    )


def velocity(spins, fields=None, couplings=None, gamma=1.0, alpha=0.0):
    if gamma <= 0 or not math.isfinite(gamma):
        raise ValueError("gamma must be finite and positive")
    if alpha < 0 or not math.isfinite(alpha):
        raise ValueError("alpha must be finite and nonnegative")
    hs = effective_fields(spins, fields, couplings)
    scale = gamma / (1.0 + alpha*alpha)
    result = []
    for m, h in zip(spins, hs):
        precession = cross(m, h)
        damping = tuple(alpha*x for x in cross(m, precession))
        result.append(tuple(-scale*(p+d) for p, d in zip(precession, damping)))
    return tuple(result)


def rates(spins, fields=None, couplings=None, gamma=1.0, alpha=0.0):
    n = len(spins)
    fields = uniform_fields(n) if fields is None else fields
    couplings = isotropic_couplings(n) if couplings is None else couplings
    hs = effective_fields(spins, fields, couplings)
    ds = velocity(spins, fields, couplings, gamma, alpha)
    total_m = tuple(sum(m[k] for m in spins) for k in range(3))
    total_dm = tuple(sum(v[k] for v in ds) for k in range(3))
    energy_rate = -sum(dot(h, v) for h, v in zip(hs, ds))
    m2_rate = 2.0 * dot(total_m, total_dm)
    predicted_energy_rate = -gamma*alpha/(1+alpha*alpha)*sum(
        dot(cross(m, h), cross(m, h)) for m, h in zip(spins, hs))
    return {"energy": energy(spins, fields, couplings),
            "energy_rate": energy_rate,
            "predicted_energy_rate": predicted_energy_rate,
            "magnetization_squared": dot(total_m, total_m),
            "magnetization_squared_rate": m2_rate,
            "max_spin_norm_rate": max(abs(2*dot(m,v)) for m,v in zip(spins,ds))}


def audit_symmetry_breaking(spins=None):
    spins = initial_spins() if spins is None else spins
    n = len(spins)
    uniform = uniform_fields(n, 1.0)
    iso = isotropic_couplings(n, 0.3)
    nonuniform = tuple((0.0, 0.0, 0.8 + 0.13*i) for i in range(n))
    anisotropic = tuple(((0.42,0.0,0.0),(0.0,0.21,0.0),(0.0,0.0,0.08))
                        for _ in range(n))
    cases = {
        "symmetric_undamped": rates(spins, uniform, iso, alpha=0.0),
        "nonuniform_field_undamped": rates(spins, nonuniform, iso, alpha=0.0),
        "anisotropic_exchange_undamped": rates(spins, uniform, anisotropic, alpha=0.0),
        "symmetric_damped": rates(spins, uniform, iso, alpha=0.35),
    }
    return cases
