#!/usr/bin/env python3
"""Numerical stress test for ordinary-graph-duals.md, section 1.2.

Checks actual polynomial fibres and the specified common-base-point paths,
not only endpoint labels. This is not interval certified, not a proof of
isotopy, and not independent review. Requires Python 3 and NumPy.

Run in the connector session on 23 September 2026:
  PASS: forbidden-ray negative control places the partner on the spoke.
  PASS (numerical only): 764640 non-carried-puncture/segment samples; odd r=3..31.
  min(distance/epsilon)=0.0229343301; max polynomial residual=3.03e-13

The general proof, not this finite floating-point test, supplies all degrees.
"""
from __future__ import annotations

import math
import numpy as np


def main() -> None:
    tested = 0
    min_scaled = math.inf
    max_residual = 0.0
    theta = 0.2718281828459045
    for r in range(3, 32, 2):
        zeta = np.exp(2j*np.pi*np.arange(r-1)/(r-1))
        rho = r**(1/(r-1))
        seeds = np.concatenate(([0j], rho*zeta))
        for eps in (1e-3, 1e-4):
            for k, zk in enumerate(zeta):
                phi_end = (theta-np.angle(zk)) % (2*np.pi)
                phases = np.linspace(np.pi, phi_end, 81)
                xs = eps*zk*np.exp(1j*phases)
                roots = np.broadcast_to(seeds, (len(xs), r)).copy()
                for _ in range(12):
                    residual = roots**r-r*roots-xs[:, None]
                    deriv = r*(roots**(r-1)-1)
                    roots -= residual/deriv
                residual = roots**r-r*roots-xs[:, None]
                max_residual = max(max_residual, float(np.max(np.abs(residual))))
                assert np.max(np.abs(residual)) < 1e-10
                # Original polynomial q, not the quadratic reduction in the proof.
                ys = r/(r+1)*roots**(r+1)-r/2*roots**2
                hub = ys[:, 0]
                end = ys[:, k+1]
                v = end-hub
                for j in range(1, r):
                    if j == k+1:
                        continue
                    w = ys[:, j]-hub
                    frac = np.clip(np.real(w*np.conj(v))/np.abs(v)**2, 0., 1.)
                    distance = np.abs(w-frac*v)
                    min_scaled = min(min_scaled, float(np.min(distance))/eps)
                    assert np.min(distance) > 1e-9, (r, eps, k, j)
                    tested += len(xs)
                # All independently chosen angular paths end at this one base point.
                assert abs(xs[-1]-eps*np.exp(1j*theta)) < 1e-15

    # Deliberately use the forbidden ray: the other puncture then blocks the spoke.
    r = 5
    rho = r**(1/(r-1))
    x = 1e-3
    t = np.array([0., rho, -rho])
    for _ in range(12):
        t -= (t**r-r*t-x)/(r*(t**(r-1)-1))
    y = r/(r+1)*t**(r+1)-r/2*t**2
    assert y[0] < y[2] < y[1], 'Forbidden-ray mutation was not detected'
    print('PASS: forbidden-ray negative control places the partner on the spoke.')
    print(f'PASS (numerical only): {tested} non-carried-puncture/segment samples; odd r=3..31.')
    print(f'min(distance/epsilon)={min_scaled:.9g}; max polynomial residual={max_residual:.3g}')
    print('Not interval certified; not a substitute for the all-degree proof or review.')


if __name__ == '__main__':
    main()
