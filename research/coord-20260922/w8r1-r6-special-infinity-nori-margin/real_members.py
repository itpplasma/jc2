"""M(end) for explicit polynomial curves, two independent routes:
(A) FORMULA: delta_2 = least degree not divisible by m' in C[p,q]
    (exact SAGBI-type leading-term reduction over QQ), M = d-1+delta2-(s-1)a.
(B) BLOWUP: literal germ at infinity sigma=1/t, w=1/q, u=p/q (boundary w=0),
    explicit blowups mod P; M = 3d-2-sum(m_b), Ctilde^2 = d^2-sum m_b^2.
Also finite cost of a given unibranch finite point (explicit blowup)."""
import sympy as sp, math, sys
from fractions import Fraction
from blowup import blowup, blowup_fast, P
import numpy as np
t = sp.symbols('t')
def modp(c):
    c = sp.Rational(c); return (int(c.p) % P) * pow(int(c.q) % P, P - 2, P) % P
def ser(poly_rev, N):  # coefficients list low->high of a polynomial in sigma
    a = np.zeros(N, dtype=np.int64)
    for i, c in enumerate(poly_rev[:N]): a[i] = modp(c)
    return a
def delta2(p, q):
    a, d = sp.degree(p, t), sp.degree(q, t); mp = math.gcd(a, d); r, s = a // mp, d // mp
    F = sp.expand(q**r - p**s)
    gens = [(i, j) for i in range(0, 2 * s + 2) for j in range(0, r + 2)]
    pw = {}
    for _ in range(400):
        if F == 0: return None
        D = sp.degree(F, t)
        if D % mp: return D
        lc = sp.Poly(F, t).LC()
        cand = [(i, j) for (i, j) in gens if i * a + j * d == D]
        if not cand: raise RuntimeError(f"degree {D} not in <a,d>")
        i, j = cand[0]
        if (i, j) not in pw: pw[(i, j)] = sp.expand(p**i * q**j)
        F = sp.expand(F - lc * pw[(i, j)])
    raise RuntimeError("no termination")
def infinity_blowup(p, q):
    a, d = sp.degree(p, t), sp.degree(q, t)
    Pc = sp.Poly(p, t).all_coeffs(); Qc = sp.Poly(q, t).all_coeffs()  # high->low
    Nn = 6 * d * d + 60
    Qh = ser(Qc, Nn); Ph = ser(Pc, Nn)       # sigma^d q(1/sigma), sigma^a p(1/sigma)
    from blowup import inv, mul
    iq = inv(Qh, Nn)
    w = np.zeros(Nn, dtype=np.int64); w[d:] = iq[:Nn - d]
    u = np.zeros(Nn, dtype=np.int64); pu = mul(Ph, iq, Nn); u[d - a:] = pu[:Nn - d + a]
    ms = blowup_fast(u, w, False, True)
    return ms
def finite_cost(p, q, t0):
    N = 200; sg = sp.symbols('sg')
    X = sp.Poly(sp.expand(p.subs(t, t0 + sg) - p.subs(t, t0)), sg).all_coeffs()[::-1]
    Y = sp.Poly(sp.expand(q.subs(t, t0 + sg) - q.subs(t, t0)), sg).all_coeffs()[::-1]
    ms = blowup(ser(X, N), ser(Y, N), False, False)
    return ms
def report(name, p, q, finite=()):
    a, d = sp.degree(p, t), sp.degree(q, t); mp = math.gcd(a, d); r, s = a // mp, d // mp
    if mp == 1:  # one pair: M = d+a-1, Ctilde^2 = a*d, 2 delta_fin = (a-1)(d-1)
        D2 = a; Mf = d + a - 1; s = 1  # so that k2 := a and m'delta2 = a*d below
        mp = d
    else:
        D2 = delta2(p, q); Mf = d - 1 + D2 - (s - 1) * a
    ms = infinity_blowup(p, q); Mb = 3 * d - 2 - sum(ms)
    dfin = ((s - 1) * a + (mp - 1) * D2 - d + 1) // 2 if s > 1 else (a - 1) * (d - 1) // 2
    print(f"{name}: (a,d)=({a},{d}) m'={mp} (r,s)=({r},{s}) delta2={D2} k2={D2-(s-1)*a}"
          f" M_formula={Mf} M_blowup={Mb} C2_blowup={d*d-sum(m*m for m in ms)} m'delta2={mp*D2}"
          f" delta_fin={dfin} inf_mults={ms}")
    for t0 in finite:
        fm = finite_cost(p, q, t0)
        print(f"   finite point t={t0}: mults={fm} cost={sum(fm)} delta={sum(m*(m-1)//2 for m in fm)}"
              f" Nori strict margin M-cost={Mf-sum(fm)}")
report("nine-sheet", t**12 + t**7, t**16 + sp.Rational(4,3)*t**11 + sp.Rational(2,9)*t**6 - sp.Rational(4,81)*t)
report("deepest s=7 (4,14)", t**4 + 4*t,
       t**14 + 14*t**11 + 70*t**8 - sp.Rational(140,3)*t**6 + 140*t**5 - 280*t**3 - 140*t**2, finite=(-1,))
report("deepest s=9 (4,18)", t**4 + 4*t,
       t**18 + 18*t**15 + 126*t**12 - sp.Rational(19656,233)*t**10 + 420*t**9 - sp.Rational(196560,233)*t**7
       + sp.Rational(21000,233)*t**6 - sp.Rational(589680,233)*t**4 - sp.Rational(696024,233)*t**3
       - sp.Rational(420336,233)*t**2 - sp.Rational(393120,233)*t, finite=(-1,))
report("(4,6) sample p=t^4+t, q=t^6+2t^5-t^3+3t", t**4 + t, t**6 + 2*t**5 - t**3 + 3*t)
report("(4,6) sample p=t^4+t, q=t^6+t^2", t**4 + t, t**6 + t**2)
report("cusp control y^2=x^3 (one pair)", t**2, t**3, finite=(0,))
