"""Flat 2-D relational geometry on a periodic square lattice.

This is a finite-difference consistency experiment on a prescribed Euclidean
background. It does not make the metric dynamical and does not identify the
lattice with physical spacetime.
"""
from __future__ import annotations
from math import cos, isfinite, pi, sin, sqrt
from typing import Sequence


def _coupling_matrix(coupling: Sequence[Sequence[float]]):
    c = tuple(tuple(float(x) for x in row) for row in coupling)
    if not c or any(len(row) != len(c) for row in c):
        raise ValueError("coupling must be a nonempty square matrix")
    if any(not isfinite(x) for row in c for x in row):
        raise ValueError("coupling entries must be finite")
    if any(abs(c[i][j] - c[j][i]) > 1e-12 for i in range(len(c)) for j in range(len(c))):
        raise ValueError("coupling must be symmetric")
    return c


def periodic_square_lattice(node_count: int, length: float):
    """Return periodic N x N neighbor indices and grid spacing."""
    if not isinstance(node_count, int) or node_count < 8:
        raise ValueError("node_count must be an integer >= 8")
    if not isfinite(length) or length <= 0:
        raise ValueError("length must be finite and positive")
    grid = tuple(tuple((((i+1)%node_count,j),((i-1)%node_count,j),
                        (i,(j+1)%node_count),(i,(j-1)%node_count))
                       for j in range(node_count)) for i in range(node_count))
    return grid, length/node_count


def sampled_plane_wave(node_count, length, amplitudes, mode_x=2, mode_y=1, phase="cos"):
    if not isinstance(node_count, int) or node_count < 8 or not isfinite(length) or length <= 0:
        raise ValueError("node_count >= 8 and positive finite length required")
    if (not isinstance(mode_x,int) or not isinstance(mode_y,int) or mode_x < 0 or mode_y < 0
        or 2*max(mode_x,mode_y) >= node_count or mode_x+mode_y == 0):
        raise ValueError("mode pair must be nonzero, nonnegative, and below Nyquist")
    if phase not in ("cos","sin"):
        raise ValueError("phase must be cos or sin")
    amps=tuple(float(a) for a in amplitudes)
    if not amps or any(not isfinite(a) for a in amps):
        raise ValueError("amplitudes must be nonempty and finite")
    fn=cos if phase=="cos" else sin
    kx,ky=2*pi*mode_x/length,2*pi*mode_y/length
    return tuple(tuple(tuple(a*fn(kx*i*length/node_count+ky*j*length/node_count)
                             for j in range(node_count)) for i in range(node_count))
                 for a in amps)


def continuum_energy_2d(amplitudes,coupling,length,mode_x=2,mode_y=1):
    c=_coupling_matrix(coupling)
    amps=tuple(float(a) for a in amplitudes)
    if len(amps)!=len(c) or any(not isfinite(a) for a in amps):
        raise ValueError("amplitudes must be finite and match coupling dimension")
    if not isfinite(length) or length<=0 or mode_x<0 or mode_y<0 or mode_x+mode_y==0:
        raise ValueError("positive length and nonzero nonnegative mode pair required")
    k2=(2*pi/length)**2*(mode_x**2+mode_y**2)
    quad=sum(amps[a]*c[a][b]*amps[b] for a in range(len(amps)) for b in range(len(amps)))
    return 0.25*length**2*k2*quad


def graph_relational_energy_2d(fields,coupling):
    c=_coupling_matrix(coupling)
    values=tuple(tuple(tuple(float(v) for v in row) for row in f) for f in fields)
    sectors=len(c)
    if len(values)!=sectors or not values:
        raise ValueError("field count must match coupling dimension")
    n=len(values[0])
    if n==0 or any(len(f)!=n or any(len(row)!=n for row in f) for f in values):
        raise ValueError("each field must be a nonempty square grid")
    if any(not isfinite(v) for f in values for row in f for v in row):
        raise ValueError("field values must be finite")
    total=0.0
    for i in range(n):
        for j in range(n):
            for ni,nj in (((i+1)%n,j),(i,(j+1)%n)):
                d=[values[a][i][j]-values[a][ni][nj] for a in range(sectors)]
                total += 0.5*sum(d[a]*c[a][b]*d[b] for a in range(sectors) for b in range(sectors))
    return total


def discrete_operator_2d(fields,coupling,length):
    c=_coupling_matrix(coupling)
    values=tuple(tuple(tuple(float(v) for v in row) for row in f) for f in fields)
    if len(values)!=len(c) or not values:
        raise ValueError("field count must match coupling dimension")
    n=len(values[0])
    if n==0 or any(len(f)!=n or any(len(row)!=n for row in f) for f in values):
        raise ValueError("each field must be a nonempty square grid")
    if any(not isfinite(v) for f in values for row in f for v in row):
        raise ValueError("field values must be finite")
    if not isfinite(length) or length<=0:
        raise ValueError("length must be finite and positive")
    h2=(length/n)**2
    lap=[]
    for f in values:
        lap.append(tuple(tuple((4*f[i][j]-f[(i-1)%n][j]-f[(i+1)%n][j]
                                -f[i][(j-1)%n]-f[i][(j+1)%n])/h2
                               for j in range(n)) for i in range(n)))
    return tuple(tuple(tuple(sum(c[a][b]*lap[b][i][j] for b in range(len(values)))
                             for j in range(n)) for i in range(n)) for a in range(len(values)))


def refinement_2d(counts=(16,32,64,128),length=2*pi,amplitudes=(1.0,0.6),
                  coupling=((1.0,0.25),(0.25,1.5)),mode_x=2,mode_y=1):
    c=_coupling_matrix(coupling)
    exact_e=continuum_energy_2d(amplitudes,c,length,mode_x,mode_y)
    k2=(2*pi/length)**2*(mode_x**2+mode_y**2)
    rows=[]
    for n in counts:
        fields=sampled_plane_wave(n,length,amplitudes,mode_x,mode_y)
        energy=graph_relational_energy_2d(fields,c)
        op=discrete_operator_2d(fields,c,length)
        exact_op=tuple(tuple(tuple(sum(c[a][b]*k2*fields[b][i][j]
                                         for b in range(len(amplitudes)))
                                   for j in range(n)) for i in range(n))
                           for a in range(len(amplitudes)))
        err2=sum((op[a][i][j]-exact_op[a][i][j])**2 for a in range(len(amplitudes))
                 for i in range(n) for j in range(n))
        norm2=sum(v*v for f in exact_op for row in f for v in row)
        err=sqrt(err2/(len(amplitudes)*n*n))
        norm=sqrt(norm2/(len(amplitudes)*n*n))
        rows.append({"nodes_per_side":n,"spacing":length/n,"graph_energy":energy,
                     "continuum_energy":exact_e,
                     "relative_energy_error":abs(energy-exact_e)/max(abs(exact_e),1e-30),
                     "operator_rms_error":err,
                     "relative_operator_error":err/max(norm,1e-30)})
    return rows
