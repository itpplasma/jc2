#!/usr/bin/env python3
"""Numeric (floating point, exploratory only) chord scan along the three rays
x = zeta^k u, u in (-3, 0], for p = t^4 + 4t and a real polynomial q, plus a
numeric cross-check of the symbolic G_j of si_corridor_certificate at one s.
Reports min |Im lambda_j| with lambda_j = (Y_j - Y_-)/(Y_+ - Y_-), j = 3, 4,
and whether a genuine chord crossing (Im changes sign with Re in [0,1]) occurs.
NOT a certificate.  Worker SI-deepest-residual, 21 Sep 2026."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
import sympy
from sympy import Poly, symbols
from deepest_separation_directions import T

ZETA = np.exp(2j*np.pi/3)

def punctures(qc, k, u):
    """roots z of z^4+4z-u, split into (real z_-, z_+) and (z_3, z_4); return Y's."""
    z = np.roots([1, 0, 0, 4, -u])
    real = sorted([r.real for r in z if abs(r.imag) < 1e-9])
    non = [r for r in z if abs(r.imag) >= 1e-9]
    if len(real) != 2: return None
    Y = lambda zz: np.polyval(qc, ZETA**k * zz)
    return Y(real[0]), Y(real[1]), [Y(zz) for zz in non]

def scan(q, k, ngrid=4000, u0=-3 + 1e-6):
    qc = [float(c) for c in Poly(q, T).all_coeffs()]
    us = np.linspace(u0, 0.0, ngrid)
    minim = np.inf; crossings = []; prev = None
    for u in us:
        pr = punctures(qc, k, u)
        if pr is None: continue
        Ym, Yp, others = pr
        lam = [(Yj - Ym) / (Yp - Ym) for Yj in others]
        lam.sort(key=lambda c: c.imag)          # stable labelling by Im sign
        for j, l in enumerate(lam):
            minim = min(minim, abs(l.imag))
            if prev is not None and np.sign(prev[j].imag) != np.sign(l.imag) and -0.05 <= l.real <= 1.05:
                crossings.append((u, j, l))
        prev = lam
    return minim, crossings

def real_corridor(q, ngrid=4000):
    qc = [float(c) for c in Poly(q, T).all_coeffs()]
    m = np.inf
    for u in np.linspace(-3 + 1e-6, 0, ngrid):
        pr = punctures(qc, 0, u)
        if pr is None: continue
        Ym, Yp, others = pr
        m = min(m, min(abs(o.imag) for o in others), abs(Yp - Ym))
    return m

def crosscheck_G(q, k, s_val=-1.8):
    """Compare symbolic G_j (via chord_norm internals) with numeric evaluation."""
    from si_corridor_certificate import chord_norm, s as S
    N, (A, Bw) = chord_norm(q, k)
    sym = float(sympy.sympify(A).subs(S, s_val)) + np.sqrt(3) * float(sympy.sympify(Bw).subs(S, s_val))
    v = (s_val**3 + 4) / (2*s_val); w = (s_val**3 - 4) / (2*s_val); u = -v*w
    dd = np.sqrt(-(s_val**3 + 8) / s_val); bb = np.sqrt((s_val**3 - 8) / (4*s_val))
    qc = [float(c) for c in Poly(q, T).all_coeffs()]
    Y = lambda zz: np.polyval(qc, ZETA**k * zz)
    Yp, Ym = Y((s_val + dd)/2), Y((s_val - dd)/2)
    G = [((Y(-s_val/2 + sg*1j*bb) - Ym) * np.conj(Yp - Ym)).imag for sg in (1, -1)]
    return sym, G[0]*G[1], u

if __name__ == '__main__':
    from si_residual_folds import residual_member
    q5, *_ = residual_member(5, lam=0)
    print("cross-check G3*G4 symbolic vs numeric, s=5 member, ray 1:", crosscheck_G(q5, 1))
    print("cross-check ray 2:", crosscheck_G(q5, 2))
    for name, q in [('s5 lam=0', q5), ('s5 non-deepest q+(t+1)^2', q5 + (T + 1)**2),
                    ('s5 nu1=0 (lam=10/3)', residual_member(5, lam=sympy.Rational(10, 3))[0])]:
        print(f"== {name}: real-corridor min sep {real_corridor(q):.4g}")
        for k in (1, 2):
            m, cr = scan(q, k)
            print(f"   ray {k}: min|Im lambda|={m:.4g}  crossings={cr[:3]}")
    print("== lambda scan of the s=5 family (a3 = lam):")
    for lam in [-20, -10, -5, -2, -1, 1, 2, 3, 5, 10, 20, 50]:
        q, *_ = residual_member(5, lam=sympy.Integer(lam))
        rc = real_corridor(q)
        row = [f"lam={lam:>4}: real {rc:.3g}"]
        for k in (1, 2):
            m, cr = scan(q, k, ngrid=1500)
            row.append(f"ray{k} min|Im|={m:.3g} cross={len(cr)}")
        print("   " + " | ".join(row))
