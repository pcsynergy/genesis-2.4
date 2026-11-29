"""Prescribed conformal 2-D curved geometry and relational scalar fields."""
from math import isfinite, pi, cos, exp, sqrt


def _validate_fields(fields):
    values=tuple(tuple(tuple(float(v) for v in row) for row in f) for f in fields)
    if not values:
        raise ValueError("at least one field required")
    n=len(values[0])
    if n<8 or any(len(f)!=n or any(len(row)!=n for row in f) for f in values):
        raise ValueError("fields must be square grids with side >= 8")
    if any(not isfinite(v) for f in values for row in f for v in row):
        raise ValueError("field values must be finite")
    return values


def _validate_coupling(c, sectors):
    c=tuple(tuple(float(v) for v in row) for row in c)
    if len(c)!=sectors or any(len(row)!=sectors for row in c):
        raise ValueError("coupling dimension must match field count")
    if any(not isfinite(v) for row in c for v in row):
        raise ValueError("coupling must be finite")
    if any(abs(c[i][j]-c[j][i])>1e-12 for i in range(sectors) for j in range(sectors)):
        raise ValueError("coupling must be symmetric")
    return c


def conformal_factor(n, length, epsilon=0.2):
    if not isinstance(n,int) or n<8 or not isfinite(length) or length<=0 or not isfinite(epsilon):
        raise ValueError("require n >= 8, positive length, and finite epsilon")
    return tuple(tuple(epsilon*cos(2*pi*i/n)*cos(2*pi*j/n)
                       for j in range(n)) for i in range(n))


def conformal_metric(n, length, epsilon=0.2):
    sigma=conformal_factor(n,length,epsilon)
    return tuple(tuple((exp(2*sigma[i][j]),0.0,exp(2*sigma[i][j]))
                       for j in range(n)) for i in range(n))


def sample_field(n, length, amplitude=1.0, mode_x=2, mode_y=1):
    if (not isinstance(n,int) or n<8 or not isfinite(length) or length<=0
        or not isfinite(amplitude) or not isinstance(mode_x,int) or not isinstance(mode_y,int)
        or mode_x<0 or mode_y<0 or mode_x+mode_y==0 or 2*max(mode_x,mode_y)>=n):
        raise ValueError("invalid grid, amplitude, or Fourier mode")
    return tuple(tuple(amplitude*cos(2*pi*(mode_x*i+mode_y*j)/n)
                       for j in range(n)) for i in range(n))


def curved_relational_energy_2d(fields, coupling, length, epsilon=0.2):
    values=_validate_fields(fields)
    c=_validate_coupling(coupling,len(values))
    if not isfinite(length) or length<=0 or not isfinite(epsilon):
        raise ValueError("invalid geometry parameters")
    n=len(values[0])
    total=0.0
    # In exactly 2-D, sqrt(det(g))*g^ij = delta^ij for g=e^(2 sigma)delta.
    for i in range(n):
        for j in range(n):
            for ni,nj in (((i+1)%n,j),(i,(j+1)%n)):
                d=[values[a][i][j]-values[a][ni][nj] for a in range(len(values))]
                total += 0.5*sum(d[a]*c[a][b]*d[b]
                                 for a in range(len(values)) for b in range(len(values)))
    return total


def laplace_beltrami_conformal_2d(field, length, epsilon=0.2):
    f=_validate_fields((field,))[0]
    n=len(f)
    if not isfinite(length) or length<=0 or not isfinite(epsilon):
        raise ValueError("invalid geometry parameters")
    sigma=conformal_factor(n,length,epsilon)
    h2=(length/n)**2
    return tuple(tuple(exp(-2*sigma[i][j]) *
                 (f[(i+1)%n][j]+f[(i-1)%n][j]+f[i][(j+1)%n]
                  +f[i][(j-1)%n]-4*f[i][j])/h2
                 for j in range(n)) for i in range(n))


def discrete_curved_operator_2d(fields, coupling, length, epsilon=0.2):
    values=_validate_fields(fields)
    c=_validate_coupling(coupling,len(values))
    lap=[laplace_beltrami_conformal_2d(f,length,epsilon) for f in values]
    n=len(values[0])
    return tuple(tuple(tuple(sum(c[a][b]*lap[b][i][j] for b in range(len(values)))
                             for j in range(n)) for i in range(n))
                 for a in range(len(values)))


def gaussian_curvature_conformal_2d(n, length, epsilon=0.2):
    sigma=conformal_factor(n,length,epsilon)
    h2=(length/n)**2
    return tuple(tuple(-exp(-2*sigma[i][j]) *
                 (sigma[(i+1)%n][j]+sigma[(i-1)%n][j]
                  +sigma[i][(j+1)%n]+sigma[i][(j-1)%n]-4*sigma[i][j])/h2
                 for j in range(n)) for i in range(n))


def curved_refinement_2d(counts=(16,32,64,128), length=2*pi,
                         amplitudes=(1.0,0.6), coupling=((1.0,0.25),(0.25,1.5)),
                         mode_x=2, mode_y=1, epsilon=0.2):
    from math import exp
    c=_validate_coupling(coupling,len(amplitudes))
    rows=[]
    for n in counts:
        fields=tuple(sample_field(n,length,a,mode_x,mode_y) for a in amplitudes)
        sigma=conformal_factor(n,length,epsilon)
        actual=discrete_curved_operator_2d(fields,c,length,epsilon)
        k2=(2*pi/length)**2*(mode_x**2+mode_y**2)
        exact=tuple(tuple(tuple(sum(c[a][b]*exp(-2*sigma[i][j])*(-k2*fields[b][i][j])
                                    for b in range(len(amplitudes)))
                               for j in range(n)) for i in range(n))
                     for a in range(len(amplitudes)))
        error2=sum((actual[a][i][j]-exact[a][i][j])**2
                   for a in range(len(amplitudes)) for i in range(n) for j in range(n))
        norm2=sum(v*v for f in exact for row in f for v in row)
        error=sqrt(error2/(len(amplitudes)*n*n))
        norm=sqrt(norm2/(len(amplitudes)*n*n))
        curvature=gaussian_curvature_conformal_2d(n,length,epsilon)
        rows.append({"nodes_per_side":n,"spacing":length/n,
                     "relative_operator_error":error/max(norm,1e-30),
                     "curvature_min":min(min(row) for row in curvature),
                     "curvature_max":max(max(row) for row in curvature),
                     "curvature_mean":sum(sum(row) for row in curvature)/(n*n),
                     "energy":curved_relational_energy_2d(fields,c,length,epsilon)})
    return rows
