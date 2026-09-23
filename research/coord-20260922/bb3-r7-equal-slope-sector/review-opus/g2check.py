# (G1)-(G2) numeric check for non-coprime D=(t^r, t^s + t^e): crossings of D_v with {eta=0} at scale V
# are s distinct xi-values clustering in groups of g=gcd(r,s); double-point parameters of D stay bounded.
import numpy as np, math
from itertools import product
def run(r, s, e, V):
    # q(t)+V^s = 0, t = V tau; xi = t^r / V^r
    c = np.zeros(s+1, complex); c[0] = 1; c[s-e] += 1; c[s] += V**s
    ts = np.roots(c); xi = ts**r / V**r
    d = np.abs(xi[:, None] - xi[None, :]) + np.eye(s)*1e9
    return sorted(np.round(np.abs(xi), 6)), d.min(), np.sort(d.min(axis=1))
def doublepts(r, s, e):
    # D(t)=D(u), u = zeta t with zeta^r = 1, zeta != 1: q(zeta t) = q(t)
    out = []
    for k in range(1, r):
        z = np.exp(2j*np.pi*k/r)
        c = np.zeros(s+1, complex); c[0] = z**s - 1; c[s-e] += z**e - 1
        if abs(c[0]) < 1e-12 and abs(c[s-e]) < 1e-12: return None  # not birational
        c[np.abs(c) < 1e-9] = 0; c = np.trim_zeros(np.trim_zeros(c, 'b'), 'f'); rts = np.roots(c) if len(c) > 1 else []
        out += [abs(x) for x in rts]
    return max(out) if out else 0
for (r, s, e) in [(4, 6, 1), (4, 6, 5), (4, 10, 1), (6, 9, 1), (6, 9, 4)]:
    g = math.gcd(r, s); M = doublepts(r, s, e)
    for V in [10.0, 40.0]:
        absxi, dmin, _ = run(r, s, e, V)
        print('(r,s,e)=(%d,%d,%d) g=%d V=%g: #xi=%d min|xi_k-xi_l|=%.3e, max|t| over double pts=%.3f (tau=%.3e) vs |tau_k|=1'
              % (r, s, e, g, V, len(absxi), dmin, M, M/V))
