#!/usr/bin/env python3
"""Falsification (a) of alternative (i): rigid deepest residual members WITH
smooth folds.  p = t^4 + 4t, r = 2, type (4, 2s), s odd.  A unibranch A_{2k}
singularity is forced at the simple p-critical parameter t = -1 with
k = (s-3)/2 = s-2-floor((s-1)/2) - 0, i.e. delta_bad = beta exactly, leaving the
other two p-critical parameters -zeta, -zeta^2 as smooth folds (q' != 0).

All arithmetic exact (sympy over QQ).  Imports the lane tool
deepest_separation_directions.py (deepest_member, analyse).
Worker SI-deepest-residual, 21 Sep 2026.  Evidence only.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
from fractions import Fraction as Fr
import sympy
from sympy import symbols, Poly, gcd, diff, factor_list, resultant, sqf_part, Rational, QQ, sqrt
from deepest_separation_directions import deepest_member, analyse, T

u, v, x = symbols('u v x')
P = T**4 + 4*T
R_ = 2

def series_u_of_v(order):
    """x - x0 = 6 v^2 with x - x0 = 6u^2 - 4u^3 + u^4.  v = u*sqrt(1 - 2u/3 + u^2/6);
    return u(v) as a polynomial in v truncated at v^order (exact)."""
    fv = sympy.series(u*sqrt(1 - Rational(2, 3)*u + u**2/6), u, 0, order + 1).removeO()
    # reversion by fixed point: u = v - (fv - u)
    U = v
    for _ in range(order + 1):
        U = sympy.expand(v - (fv.subs(u, U) - U))
        U = sum(U.coeff(v, i)*v**i for i in range(order + 1))
    return sympy.expand(U)

def branch_odd_coeffs(qpoly, order):
    """Coefficients of v^1, v^3, ..., v^order in Y(v) = q(-1+u(v)) - q(-1)."""
    U = series_u_of_v(order)
    sh = sympy.expand(qpoly.subs(T, -1 + u) - qpoly.subs(T, -1))
    Y = sum(sh.coeff(u, i)*U**i for i in range(1, order + 1))
    Y = sympy.expand(Y)
    return [Y.coeff(v, i) for i in range(1, order + 1, 2)]

def residual_member(s, lam=None):
    """Return (q, Qt, k, free) with an A_{2k} point at t=-1, k=(s-3)/2."""
    k = (s - 3) // 2
    js = [j for j in range(1, s, 2)]                # non-shear Qt coefficients
    a = symbols('a1:%d' % (len(js) + 1))
    basis = {j: deepest_member(P, R_, {j: 1}) for j in js + [s]}
    q = basis[s] + sum(ai*basis[j] for ai, j in zip(a, js))
    odd = branch_odd_coeffs(q, 2*k + 1)
    eqs = odd[:k]                                    # v^1, v^3, ..., v^(2k-1) vanish
    sol = sympy.solve(eqs, a[:k], dict=True)
    assert len(sol) == 1, sol
    q1 = sympy.expand(q.subs(sol[0]))
    free = [ai for ai in a if ai not in sol[0]]
    if lam is not None:
        q1 = sympy.expand(q1.subs({free[0]: lam}))
    top = sympy.expand(odd[k].subs(sol[0]))
    Qt = {s: 1}
    for ai, j in zip(a, js):
        val = sol[0].get(ai, ai)
        if lam is not None and ai in free: val = lam
        if val != 0: Qt[j] = val
    return q1, Qt, k, free, top

def profile(p, q):
    """Exact finite-singularity profile as in C/293 section 3."""
    A = sympy.cancel((p - p.subs(T, u)) / (T - u)); B = sympy.cancel((q - q.subs(T, u)) / (T - u))
    res = Poly(resultant(A, B, u), T)
    fl = factor_list(res.as_expr(), T)
    pd = Poly(diff(p, T), T); qd = Poly(diff(q, T), T)
    g = gcd(pd, qd)
    Rpart = sympy.Integer(1); cusp_exp = None
    for h, e in fl[1]:
        if Poly(h, T).degree() == 1 and h.subs(T, -1) == 0: cusp_exp = e
        else: Rpart *= h**e
    Rp = Poly(Rpart, T)
    sqf = gcd(Rp, Poly(diff(Rpart, T), T)).degree() == 0
    coprime = gcd(Rp, pd).degree() == 0
    Bx = Poly(sqf_part(resultant(Rpart, p - x, T)), x)      # node x-coordinates
    return dict(gcd_pq=g.as_expr(), res_factor_at_cusp=cusp_exp, degR=Rp.degree(),
                R_squarefree=sqf, R_coprime_pprime=coprime, nodes=Rp.degree() // 2,
                birational=(res.degree() > 0 or res.as_expr() != 0), Bx=Bx)

if __name__ == '__main__':
    for s in [5, 7, 9]:
        q, Qt, k, free, top = residual_member(s, lam=0)
        print(f"=== s={s}: A_{2*k} forced at t=-1; Qt={Qt}; free params={free}; top odd coeff [v^{2*k+1}]={top}")
        print("q =", q)
        pr = profile(P, q)
        for kk, vv in pr.items():
            if kk != 'Bx': print(f"   {kk}: {vv}")
        print("   B(x) node x-coords:", pr['Bx'].as_expr())
        res = analyse(P, q, verbose=False)
        print(f"   tool: e_d={res['e_d']} bad={res['bad']} dimV_inf={res['dimVinf']} dimV={res['dimV']} shears={res['shears']} nonshear(V)={res['nonshearV']}  beta=s-2-floor((s-1)/2)={s-2-(s-1)//2}")
        folds = [h for h, e in factor_list(diff(P, T), T)[1] if gcd(Poly(h, T), Poly(diff(q, T), T)).degree() == 0]
        print("   smooth-fold factors of p' (q' != 0 there):", folds)
