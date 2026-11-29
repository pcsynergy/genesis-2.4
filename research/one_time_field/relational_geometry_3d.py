"""Prescribed conformal 3-D geometry and coupled relational scalar fields.

The metric is g_ij = exp(2 sigma) delta_ij on a periodic cubic 3-torus.
This is a numerical geometry test, not a dynamical-gravity model.
"""
from math import cos, exp, isfinite, pi, sqrt


def _cube(fields):
    values=tuple(tuple(tuple(tuple(float(v) for v in line) for line in plane)
                       for plane in field) for field in fields)
    if not values:
        raise ValueError("at least one field required")
    n=len(values[0])
    if n < 8 or any(len(f)!=n or any(len(p)!=n or any(len(line)!=n for line in p)
                                     for p in f) for f in values):
        raise ValueError("fields must be cubic grids with side >= 8")
    if any(not isfinite(v) for f in values for p in f for line in p for v in line):
        raise ValueError("field values must be finite")
    return values


def _coupling(c, sectors):
    c=tuple(tuple(float(v) for v in row) for row in c)
    if len(c)!=sectors or any(len(row)!=sectors for row in c):
        raise ValueError("coupling dimension must match field count")
    if any(not isfinite(v) for row in c for v in row):
        raise ValueError("coupling must be finite")
    if any(abs(c[i][j]-c[j][i])>1e-12 for i in range(sectors) for j in range(sectors)):
        raise ValueError("coupling must be symmetric")
    return c


def conformal_factor_3d(n, epsilon=0.15):
    if not isinstance(n,int) or n<8 or not isfinite(epsilon):
        raise ValueError("require n >= 8 and finite epsilon")
    return tuple(tuple(tuple(epsilon*cos(2*pi*i/n)*cos(2*pi*j/n)*cos(2*pi*k/n)
                             for k in range(n)) for j in range(n)) for i in range(n))


def conformal_metric_3d(n, epsilon=0.15):
    sigma=conformal_factor_3d(n,epsilon)
    return tuple(tuple(tuple((exp(2*sigma[i][j][k]),0.0,0.0,
                              exp(2*sigma[i][j][k]),0.0,exp(2*sigma[i][j][k]))
                             for k in range(n)) for j in range(n)) for i in range(n))


def sample_field_3d(n, amplitude=1.0, modes=(1,1,1)):
    if (not isinstance(n,int) or n<8 or not isfinite(amplitude)
        or len(modes)!=3 or any(not isinstance(m,int) or m<0 for m in modes)
        or max(modes)==0 or 2*max(modes)>=n):
        raise ValueError("invalid grid, amplitude, or Fourier modes")
    return tuple(tuple(tuple(amplitude*cos(2*pi*(modes[0]*i+modes[1]*j+modes[2]*k)/n)
                             for k in range(n)) for j in range(n)) for i in range(n))


def laplace_beltrami_conformal_3d(field, length, epsilon=0.15):
    f=_cube((field,))[0]
    if not isfinite(length) or length<=0:
        raise ValueError("length must be finite and positive")
    n=len(f); h=length/n; h2=h*h
    sigma=conformal_factor_3d(n,epsilon)
    out=[]
    for i in range(n):
        plane=[]
        for j in range(n):
            line=[]
            for k in range(n):
                ip,im=(i+1)%n,(i-1)%n
                jp,jm=(j+1)%n,(j-1)%n
                kp,km=(k+1)%n,(k-1)%n
                lap=(f[ip][j][k]+f[im][j][k]+f[i][jp][k]+f[i][jm][k]
                     +f[i][j][kp]+f[i][j][km]-6*f[i][j][k])/h2
                grad_sigma=(
                    (sigma[ip][j][k]-sigma[im][j][k])/(2*h),
                    (sigma[i][jp][k]-sigma[i][jm][k])/(2*h),
                    (sigma[i][j][kp]-sigma[i][j][km])/(2*h))
                grad_f=(
                    (f[ip][j][k]-f[im][j][k])/(2*h),
                    (f[i][jp][k]-f[i][jm][k])/(2*h),
                    (f[i][j][kp]-f[i][j][km])/(2*h))
                dot=sum(a*b for a,b in zip(grad_sigma,grad_f))
                line.append(exp(-2*sigma[i][j][k])*(lap+dot))
            plane.append(tuple(line))
        out.append(tuple(plane))
    return tuple(out)


def scalar_curvature_conformal_3d(n, length, epsilon=0.15):
    if not isfinite(length) or length<=0:
        raise ValueError("length must be finite and positive")
    sigma=conformal_factor_3d(n,epsilon); h=length/n; h2=h*h
    result=[]
    for i in range(n):
        plane=[]
        for j in range(n):
            line=[]
            for k in range(n):
                ip,im=(i+1)%n,(i-1)%n
                jp,jm=(j+1)%n,(j-1)%n
                kp,km=(k+1)%n,(k-1)%n
                s=sigma[i][j][k]
                lap=(sigma[ip][j][k]+sigma[im][j][k]+sigma[i][jp][k]
                     +sigma[i][jm][k]+sigma[i][j][kp]+sigma[i][j][km]-6*s)/h2
                grad=(
                    (sigma[ip][j][k]-sigma[im][j][k])/(2*h),
                    (sigma[i][jp][k]-sigma[i][jm][k])/(2*h),
                    (sigma[i][j][kp]-sigma[i][j][km])/(2*h))
                line.append(exp(-2*s)*(-4*lap-2*sum(v*v for v in grad)))
            plane.append(tuple(line))
        result.append(tuple(plane))
    return tuple(result)


def relational_energy_3d(fields, coupling, length, epsilon=0.15):
    values=_cube(fields); c=_coupling(coupling,len(values))
    if not isfinite(length) or length<=0 or not isfinite(epsilon):
        raise ValueError("invalid geometry parameters")
    n=len(values[0]); h=length/n; sigma=conformal_factor_3d(n,epsilon)
    energy=0.0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for ni,nj,nk in (((i+1)%n,j,k),(i,(j+1)%n,k),(i,j,(k+1)%n)):
                    weight=exp(0.5*(sigma[i][j][k]+sigma[ni][nj][nk]))
                    d=[values[a][i][j][k]-values[a][ni][nj][nk] for a in range(len(values))]
                    energy += 0.5*weight*h*sum(d[a]*c[a][b]*d[b]
                                               for a in range(len(values)) for b in range(len(values)))
    return energy


def coupled_operator_3d(fields, coupling, length, epsilon=0.15):
    values=_cube(fields); c=_coupling(coupling,len(values))
    laps=[laplace_beltrami_conformal_3d(f,length,epsilon) for f in values]
    n=len(values[0])
    return tuple(tuple(tuple(tuple(sum(c[a][b]*laps[b][i][j][k] for b in range(len(values)))
                                   for k in range(n)) for j in range(n)) for i in range(n))
                         for a in range(len(values)))


def refinement_3d(counts=(12,24,48), length=2*pi, epsilon=0.15):
    rows=[]
    modes=(1,1,1); wave=tuple(2*pi*m/length for m in modes)
    k2=sum(v*v for v in wave)
    for n in counts:
        f=sample_field_3d(n,modes=modes)
        actual=laplace_beltrami_conformal_3d(f,length,epsilon)
        sigma=conformal_factor_3d(n,epsilon)
        exact=[]
        for i in range(n):
            plane=[]
            for j in range(n):
                line=[]
                for k in range(n):
                    phase=2*pi*(i+j+k)/n
                    value=cos(phase)
                    # grad(sigma).grad(f), with sigma=eps*cos(x)cos(y)cos(z)
                    x,y,z=2*pi*i/n,2*pi*j/n,2*pi*k/n
                    gs=(-epsilon*sin_safe(x)*cos(y)*cos(z),
                        -epsilon*cos(x)*sin_safe(y)*cos(z),
                        -epsilon*cos(x)*cos(y)*sin_safe(z))
                    gf=tuple(-wave[a]*sin_safe(phase) for a in range(3))
                    line.append(exp(-2*sigma[i][j][k])*(-k2*value+sum(gs[a]*gf[a] for a in range(3))))
                plane.append(tuple(line))
            exact.append(tuple(plane))
        err=sum((actual[i][j][k]-exact[i][j][k])**2 for i in range(n) for j in range(n) for k in range(n))
        norm=sum(v*v for p in exact for line in p for v in line)
        curvature=scalar_curvature_conformal_3d(n,length,epsilon)
        rows.append({"nodes_per_side":n,"spacing":length/n,
                     "relative_operator_error":sqrt(err/max(norm,1e-30)),
                     "scalar_curvature_min":min(v for p in curvature for line in p for v in line),
                     "scalar_curvature_max":max(v for p in curvature for line in p for v in line),
                     "energy":relational_energy_3d((f,),((1.0,),),length,epsilon)})
    return rows


def sin_safe(x):
    from math import sin
    return sin(x)
