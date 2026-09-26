"""Certify that the local loops lie in a Milnor ball: r_loop < r_M, where r_M is the smallest
distance from p of a critical point of g(t)=|c(t)-p|^2 on the parametrized curve, t != t_p."""
import numpy as np, sys
from scipy.optimize import fsolve
curves = {'B4': (lambda t: t**3-3*t, lambda t: t**4-2*t**2, lambda t: 3*t**2-3, lambda t: 4*t**3-4*t),
          'L5': (lambda t: t**3-3*t, lambda t: t**5-2.5*t**4+5*t**2-5*t, lambda t: 3*t**2-3, lambda t: 5*t**4-10*t**3+10*t-5)}
X0 = -0.3 - 1.5j
for name, (xt, yt, dx, dy) in curves.items():
    for tp in (1.0, -1.0):
        p = np.array([xt(tp), yt(tp)])
        def F(v):
            t = v[0] + 1j*v[1]
            h = dx(t)*np.conj(xt(t)-p[0]) + dy(t)*np.conj(yt(t)-p[1])
            return [h.real, h.imag]
        crit = []
        for a in np.linspace(-4, 4, 81):
            for b in np.linspace(-4, 4, 81):
                sol, info, ier, msg = fsolve(F, [a, b], full_output=True)
                if ier == 1 and abs(complex(*F(sol)[:2])) < 1e-9:
                    t = sol[0] + 1j*sol[1]
                    if abs(t - tp) > 1e-5 and all(abs(t - s) > 1e-6 for s in crit):
                        crit.append(t)
        dists = sorted(np.sqrt(abs(xt(t)-p[0])**2 + abs(yt(t)-p[1])**2) for t in crit)
        rM = dists[0]
        for rho in (0.2, 0.05):
            c = p[0].real; u = (X0 - c)/abs(X0 - c); x1 = c + rho*u
            # local loop points: roots of the branch near p over x1 (param t with x(t)=x1, t near tp)
            ts = np.roots([1, 0, -3, -x1]); ys = [yt(t) for t in ts]
            near = sorted(ys, key=lambda y: abs(y - p[1]))[:2]
            rloop = max(np.sqrt(abs(x1 - p[0])**2 + abs(y - p[1])**2) for y in near) + 2e-4
            print('%s cusp t=%+.0f  r_M=%.4f  (next crit dists %s)  rho=%.2f r_loop=%.4f  %s' % (
                name, tp, rM, np.round(dists[1:3], 3), rho, rloop, 'OK' if rloop < rM else 'NOT CERTIFIED'))
