"""Experiments 5-10: static dynamical conformal metric toy model.

This is a Euclidean scalar--conformal-factor energy minimization model on a
periodic 3-torus. It is not Einstein gravity and has no Lorentzian dynamics.
"""
from math import cos, exp, isfinite, pi, sqrt


def _grid(n, fn):
    return tuple(tuple(tuple(float(fn(i,j,k)) for k in range(n))
                       for j in range(n)) for i in range(n))


def _validate(n, length, kappa, mass2, quartic, coupling):
    if not isinstance(n, int) or n < 6:
        raise ValueError("n must be an integer >= 6")
    vals=(length,kappa,mass2,quartic,coupling)
    if any(not isfinite(v) for v in vals) or length <= 0 or kappa <= 0 or mass2 <= 0 or quartic < 0 or coupling < 0:
        raise ValueError("invalid model parameters")


def periodic_scalar_field(n, amplitude=1.0, modes=(1,1,1)):
    if not isinstance(n,int) or n<6 or not isfinite(amplitude) or len(modes)!=3:
        raise ValueError("invalid field specification")
    if any(not isinstance(m,int) or m<0 for m in modes) or max(modes)==0 or 2*max(modes)>=n:
        raise ValueError("invalid Fourier modes")
    return _grid(n,lambda i,j,k: amplitude*cos(2*pi*(modes[0]*i+modes[1]*j+modes[2]*k)/n))


def _source(field, length):
    n=len(field); h=length/n; out=[]
    for i in range(n):
        plane=[]
        for j in range(n):
            line=[]
            for k in range(n):
                grads=((field[(i+1)%n][j][k]-field[(i-1)%n][j][k])/(2*h),
                       (field[i][(j+1)%n][k]-field[i][(j-1)%n][k])/(2*h),
                       (field[i][j][(k+1)%n]-field[i][j][(k-1)%n])/(2*h))
                line.append(sum(x*x for x in grads))
            plane.append(tuple(line))
        out.append(tuple(plane))
    return tuple(out)


def _energy_gradient(sigma, source, length, kappa, mass2, quartic, coupling):
    n=len(sigma); h=length/n; invh2=1/(h*h)
    energy=0.0; grad=[[[0.0]*n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                s=sigma[i][j][k]
                lap=(sigma[(i+1)%n][j][k]+sigma[(i-1)%n][j][k]
                     +sigma[i][(j+1)%n][k]+sigma[i][(j-1)%n][k]
                     +sigma[i][j][(k+1)%n]+sigma[i][j][(k-1)%n]-6*s)*invh2
                energy += (0.5*kappa*((sigma[(i+1)%n][j][k]-s)**2
                    +(sigma[i][(j+1)%n][k]-s)**2+(sigma[i][j][(k+1)%n]-s)**2)*invh2
                    +0.5*mass2*s*s+0.25*quartic*s**4
                    +0.5*coupling*exp(s)*source[i][j][k])
                grad[i][j][k]=(-kappa*lap+mass2*s+quartic*s**3
                               +0.5*coupling*exp(s)*source[i][j][k])
    return energy,grad


def solve_dynamical_metric(field, length=2*pi, kappa=1.0, mass2=1.0,
                           quartic=0.2, coupling=1.0, initial_sigma=None,
                           tolerance=1e-8, max_iterations=5000):
    """Minimize E[sigma,phi]; return sigma and auditable solver diagnostics."""
    n=len(field); _validate(n,length,kappa,mass2,quartic,coupling)
    if not isfinite(tolerance) or tolerance<=0 or not isinstance(max_iterations,int) or max_iterations<1:
        raise ValueError("invalid solver controls")
    source=_source(field,length)
    if initial_sigma is None:
        sigma=[[[0.0]*n for _ in range(n)] for _ in range(n)]
    else:
        if len(initial_sigma)!=n or any(len(p)!=n for p in initial_sigma) or any(len(line)!=n for p in initial_sigma for line in p):
            raise ValueError("initial sigma must match field grid")
        sigma=[[[float(initial_sigma[i][j][k]) for k in range(n)] for j in range(n)] for i in range(n)]
        if any(not isfinite(v) for p in sigma for line in p for v in line):
            raise ValueError("initial sigma must be finite")
    energy,grad=_energy_gradient(sigma,source,length,kappa,mass2,quartic,coupling)
    history=[energy]; converged=False; iterations=0
    for iteration in range(max_iterations):
        gmax=max(abs(v) for p in grad for line in p for v in line)
        if gmax<tolerance:
            converged=True; break
        norm2=sum(v*v for p in grad for line in p for v in line)
        step=min(0.2,0.8/(mass2+12*kappa/(length/n)**2+quartic*4+coupling))
        accepted=False
        for _ in range(40):
            trial=[[[sigma[i][j][k]-step*grad[i][j][k] for k in range(n)]
                    for j in range(n)] for i in range(n)]
            new_energy,new_grad=_energy_gradient(trial,source,length,kappa,mass2,quartic,coupling)
            if new_energy <= energy-1e-4*step*norm2:
                sigma,energy,grad=trial,new_energy,new_grad
                history.append(energy); accepted=True; break
            step*=0.5
        if not accepted:
            if gmax<1e-6:
                converged=True
            break
        iterations=iteration+1
    residual=max(abs(v) for p in grad for line in p for v in line)
    return {"sigma":tuple(tuple(tuple(row) for row in plane) for plane in sigma),
            "energy":energy,"initial_energy":history[0],"iterations":iterations,
            "residual":residual,"converged":converged,"energy_history":tuple(history)}


def mean_abs(grid):
    n=len(grid)
    return sum(abs(v) for p in grid for line in p for v in line)/(n**3)


def experiment_5_emergence(n=8, coupling=1.0):
    field=periodic_scalar_field(n)
    result=solve_dynamical_metric(field,coupling=coupling)
    return {"experiment":5,"mean_abs_sigma":mean_abs(result["sigma"]),**{k:result[k] for k in ("energy","iterations","residual","converged")}}


def experiment_6_source_response(couplings=(0.0,0.25,0.5,1.0,2.0), n=8):
    field=periodic_scalar_field(n)
    rows=[]
    for c in couplings:
        r=solve_dynamical_metric(field,coupling=float(c))
        rows.append({"coupling":float(c),"mean_abs_sigma":mean_abs(r["sigma"]),
                     "residual":r["residual"],"converged":r["converged"]})
    return rows


def experiment_7_grid_refinement(counts=(6,8,10), coupling=1.0):
    rows=[]
    for n in counts:
        r=solve_dynamical_metric(periodic_scalar_field(n),coupling=coupling)
        rows.append({"n":n,"mean_abs_sigma":mean_abs(r["sigma"]),
                     "residual":r["residual"],"iterations":r["iterations"],
                     "converged":r["converged"]})
    return rows


def experiment_8_initial_state_stability(n=8):
    field=periodic_scalar_field(n)
    zero=tuple(tuple(tuple(0.0 for _ in range(n)) for _ in range(n)) for _ in range(n))
    perturbed=tuple(tuple(tuple(0.03*cos(2*pi*(i+j+k)/n) for k in range(n))
                          for j in range(n)) for i in range(n))
    a=solve_dynamical_metric(field,initial_sigma=zero)
    b=solve_dynamical_metric(field,initial_sigma=perturbed)
    difference=sqrt(sum((a["sigma"][i][j][k]-b["sigma"][i][j][k])**2
                         for i in range(n) for j in range(n) for k in range(n))/(n**3))
    return {"both_converged":a["converged"] and b["converged"],
            "solution_rms_difference":difference,"energy_difference":abs(a["energy"]-b["energy"]),
            "residual_a":a["residual"],"residual_b":b["residual"]}


def experiment_9_fixed_vs_dynamic(n=8):
    field=periodic_scalar_field(n); source=_source(field,2*pi)
    fixed_sigma=tuple(tuple(tuple(0.0 for _ in range(n)) for _ in range(n)) for _ in range(n))
    fixed_energy=_energy_gradient(fixed_sigma,source,2*pi,1.0,1.0,0.2,1.0)[0]
    dynamic=solve_dynamical_metric(field)
    return {"fixed_background_energy":fixed_energy,"relaxed_metric_energy":dynamic["energy"],
            "energy_reduction":fixed_energy-dynamic["energy"],
            "mean_abs_sigma":mean_abs(dynamic["sigma"]),"converged":dynamic["converged"]}


def experiment_10_parameter_sensitivity(kappas=(0.5,1.0,2.0), masses=(0.5,1.0,2.0), n=8):
    field=periodic_scalar_field(n); rows=[]
    for kappa in kappas:
        for mass2 in masses:
            r=solve_dynamical_metric(field,kappa=float(kappa),mass2=float(mass2))
            rows.append({"kappa":float(kappa),"mass2":float(mass2),
                         "mean_abs_sigma":mean_abs(r["sigma"]),
                         "residual":r["residual"],"converged":r["converged"]})
    return rows
