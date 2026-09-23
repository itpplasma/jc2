"""Analytic-model oracle for w_x: germ phi(z,w)=(w, f), f=int_0^z (s^2+w)^(e-1) ds, critical curve
M={w=-z^2} of index e, discriminant the (2,2e-1) cusp u=-s^2, v=c s^(2e-1).  Track the e M-sheets
along the Milnor-framed push-off {v^2 - c^2(-u)^(2e-1) = eps} of the cusp link, measured in units of
the meridian rotation (arg eps -> arg eps + 2 pi).  Expect w_x = 2 mod e (proof.md s.2)."""
import numpy as np, sys
from numpy.polynomial import polynomial as P
def fpoly(e, w):                       # coefficients of f(z) in z for fixed w
    g = P.polypow(np.array([w, 0, 1], dtype=complex), e-1); return np.array(P.polyint(g), dtype=complex)
def track(e, rho, eps, steps, loop):
    c = P.polyval(1.0, fpoly(e, -1.0))
    def target(par):
        s, ep = (rho*np.exp(1j*par), eps) if loop == "long" else (rho, eps*np.exp(1j*par))
        u = -s**2; v = np.sqrt(c**2*s**(4*e-2) + ep)
        if abs(v - c*s**(2*e-1)) > abs(v + c*s**(2*e-1)): v = -v
        return s, u, v
    s, u, v = target(0.0)
    cf = fpoly(e, u); cf[0] -= v
    roots = P.polyroots(cf); M = sorted(roots, key=lambda z: abs(z - s))[:e]
    cur = list(M); start = list(M)
    for k in range(1, steps + 1):
        s, u, v = target(2*np.pi*k/steps)
        cf = fpoly(e, u); cf[0] -= v; r = P.polyroots(cf)
        cur = [r[np.argmin(abs(r - z))] for z in cur]
    return [int(np.argmin([abs(z - y) for y in start])) for z in cur], start
for e in (3, 4):
    perm_m, st = track(e, 0.5, 1e-9, 4000, "mer")
    perm_l, _ = track(e, 0.5, 1e-9, 20000, "long")
    # express perm_l as a power of perm_m
    def pw(p, k):
        r = list(range(e))
        for _ in range(k): r = [p[i] for i in r]
        return r
    w = [k for k in range(e) if pw(perm_m, k) == perm_l]
    print(f"e={e} meridian perm={perm_m} longitude perm={perm_l} w_x={w}")
