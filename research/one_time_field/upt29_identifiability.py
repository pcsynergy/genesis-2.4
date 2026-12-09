"""UPT-29: observability and parameter-identification audit for UPT-28.

All datasets generated here are synthetic. The module asks whether graph
coupling alpha and mobility scale mu can be recovered from full-state
trajectories under a declared observation-noise model. It is not a fit to
physical measurements.
"""
import math
from random import Random
from research.one_time_field.upt28_coupled_network_recovery import (
    ring_species_mobility, _rk4_step, _initial_and_target,
)


def simulate_observations(coupling, mobility_scale, noise_sigma=0.0,
                          seed=2901, node_count=4, dt=0.01,
                          steps=200, sample_every=10):
    """Generate a reproducible synthetic trajectory with optional Gaussian noise."""
    if not math.isfinite(noise_sigma) or noise_sigma < 0:
        raise ValueError("noise_sigma must be finite and nonnegative")
    if sample_every < 1 or steps < 1 or steps % sample_every:
        raise ValueError("steps must be positive and divisible by sample_every")
    if mobility_scale <= 0 or coupling < 0:
        raise ValueError("mobility_scale must be positive and coupling nonnegative")
    initial, target = _initial_and_target(node_count, 0.12)
    base = ring_species_mobility(node_count, coupling)
    gamma = tuple(tuple(mobility_scale*x for x in row) for row in base)
    state = initial
    samples = [tuple(state)]
    for step in range(steps):
        state = _rk4_step(state, target, gamma, dt)
        if (step + 1) % sample_every == 0:
            samples.append(tuple(state))
    rng = Random(seed)
    if noise_sigma:
        samples = [tuple(x + rng.gauss(0.0, noise_sigma) for x in row)
                   for row in samples]
    return {
        "times": tuple(i*sample_every*dt for i in range(len(samples))),
        "observations": tuple(samples),
        "initial_state": tuple(initial),
        "target_state": tuple(target),
        "noise_sigma": noise_sigma,
    }


def _trajectory(coupling, mobility_scale, node_count, dt, steps, sample_every):
    initial, target = _initial_and_target(node_count, 0.12)
    base = ring_species_mobility(node_count, coupling)
    gamma = tuple(tuple(mobility_scale*x for x in row) for row in base)
    state = initial
    samples = [tuple(state)]
    for step in range(steps):
        state = _rk4_step(state, target, gamma, dt)
        if (step + 1) % sample_every == 0:
            samples.append(tuple(state))
    return tuple(samples)


def _mse(predicted, observed, stop):
    residuals = [(a-b) for p,o in zip(predicted[:stop], observed[:stop])
                 for a,b in zip(p,o)]
    return sum(x*x for x in residuals) / len(residuals)


def _grid_fit(observed, node_count, dt, steps, sample_every,
              train_count, alpha_bounds, mu_bounds, divisions=25):
    a_lo, a_hi = alpha_bounds
    m_lo, m_hi = mu_bounds
    best = None
    for _ in range(4):
        da = (a_hi-a_lo)/divisions
        dm = (m_hi-m_lo)/divisions
        for ia in range(divisions+1):
            alpha = a_lo + ia*da
            for im in range(divisions+1):
                mu = m_lo + im*dm
                pred = _trajectory(alpha, mu, node_count, dt, steps, sample_every)
                score = _mse(pred, observed, train_count)
                if best is None or score < best[0]:
                    best = (score, alpha, mu)
        _, alpha, mu = best
        a_lo, a_hi = max(0.0, alpha-da), alpha+da
        m_lo, m_hi = max(0.05, mu-dm), mu+dm
    return best[1], best[2], best[0]


def _null_fit(observed, node_count, dt, steps, sample_every, train_count,
              mu_bounds=(0.05, 2.0)):
    lo, hi = mu_bounds
    best = None
    for _ in range(4):
        step = (hi-lo)/80
        for i in range(81):
            mu = lo+i*step
            pred = _trajectory(0.0, mu, node_count, dt, steps, sample_every)
            score = _mse(pred, observed, train_count)
            if best is None or score < best[0]:
                best = (score, mu)
        _, mu = best
        lo, hi = max(0.05, mu-step), mu+step
    return best[1], best[0]


def identify_parameters(dataset, train_fraction=0.7,
                        alpha_bounds=(0.0, 0.8), mu_bounds=(0.5, 1.5)):
    """Fit alpha and mu on early full-state observations; evaluate held-out tail."""
    observed = dataset["observations"]
    if len(observed) < 8:
        raise ValueError("at least eight trajectory observations are required")
    if not 0.5 <= train_fraction < 0.9:
        raise ValueError("train_fraction must be in [0.5, 0.9)")
    node_count = len(observed[0])//2
    if node_count < 3 or any(len(row) != 2*node_count for row in observed):
        raise ValueError("observations must have consistent 2N state vectors, N >= 3")
    times = dataset["times"]
    if len(times) != len(observed) or any(times[i+1] <= times[i]
                                           for i in range(len(times)-1)):
        raise ValueError("times must match observations and increase strictly")
    dt = times[1]-times[0]
    if any(abs((times[i+1]-times[i])-dt) > 1e-10 for i in range(len(times)-1)):
        raise ValueError("uniform observation intervals are required")
    sample_every = 10
    # Current data generator uses dt_internal=0.01 and ten integration steps
    # between observations. Recover the internal timestep from observation spacing.
    internal_dt = dt/sample_every
    steps = (len(observed)-1)*sample_every
    train_count = max(5, min(len(observed)-2, int(len(observed)*train_fraction)))
    alpha, mu, train_mse = _grid_fit(
        observed, node_count, internal_dt, steps, sample_every, train_count,
        alpha_bounds, mu_bounds,
    )
    prediction = _trajectory(alpha, mu, node_count, internal_dt, steps, sample_every)
    null_mu, null_train_mse = _null_fit(
        observed, node_count, internal_dt, steps, sample_every, train_count
    )
    null_prediction = _trajectory(0.0, null_mu, node_count, internal_dt,
                                  steps, sample_every)
    held_count = len(observed)-train_count
    held_rmse = math.sqrt(_mse(prediction[train_count:], observed[train_count:],
                               held_count))
    null_held_rmse = math.sqrt(_mse(null_prediction[train_count:],
                                    observed[train_count:], held_count))
    train_rmse = math.sqrt(train_mse)
    null_train_rmse = math.sqrt(null_train_mse)

    # Finite-difference sensitivity columns for the training trajectory.
    ha, hm = 1e-4, 1e-4
    plus_a = _trajectory(alpha+ha, mu, node_count, internal_dt, steps, sample_every)
    minus_a = _trajectory(max(0.0, alpha-ha), mu, node_count, internal_dt, steps, sample_every)
    plus_m = _trajectory(alpha, mu+hm, node_count, internal_dt, steps, sample_every)
    minus_m = _trajectory(alpha, max(0.05, mu-hm), node_count, internal_dt, steps, sample_every)
    col_a, col_m = [], []
    for k in range(train_count):
        for j in range(len(observed[0])):
            col_a.append((plus_a[k][j]-minus_a[k][j])/(2*ha))
            col_m.append((plus_m[k][j]-minus_m[k][j])/(2*hm))
    norm_a = math.sqrt(sum(x*x for x in col_a))
    norm_m = math.sqrt(sum(x*x for x in col_m))
    correlation = (sum(a*b for a,b in zip(col_a,col_m))/(norm_a*norm_m)
                  if norm_a > 0 and norm_m > 0 else 1.0)
    return {
        "fitted_coupling": alpha,
        "fitted_mobility_scale": mu,
        "train_rmse": train_rmse,
        "heldout_rmse": held_rmse,
        "null_coupling_fitted_mobility": null_mu,
        "null_train_rmse": null_train_rmse,
        "null_heldout_rmse": null_held_rmse,
        "heldout_rmse_improvement": null_held_rmse-held_rmse,
        "sensitivity_column_correlation": correlation,
        "training_observations": train_count,
        "heldout_observations": held_count,
        "noise_sigma_assumed": dataset.get("noise_sigma", None),
        "scope": "synthetic parameter-identification audit; not empirical evidence",
    }
