#!/usr/bin/env python3
"""Exact controls for the ADM-singular-residue packet (sympy, exact rationals).

Part 1: chart arithmetic (deck action, stabiliser order g, primitivity,
        invariant-monomial bound e >= g+1).
Part 2: five explicit NON-Keller polynomial maps A--E with one missing
        prime, checked from scratch: nonproper set, chart pullback Pi = F o theta
        polynomial, index alpha along M, residue degree f, mu, Jacobian
        nonconstant, and the chart singularity data (q, n, beta, g).
Run:  python3 check_controls.py   (about one minute)
"""
import sys
from math import gcd
from functools import reduce
import sympy as sp

x, y, U, V, c, u, w = sp.symbols('x y U V c u w')


def gcd_list(vals):
    return reduce(gcd, vals, 0)


# ---------------------------------------------------------------- Part 1
def stabiliser_order(q, n, ks):
    """|{i in Z/q : q | i(n-k) for all k with b_k != 0}|."""
    return sum(1 for i in range(q) if all((i * (n - k)) % q == 0 for k in ks))


def part1():
    print("== Part 1: chart arithmetic ==")
    table = [(2, 5, [1]), (2, 5, [1, 3]), (2, 6, [1]), (3, 7, [1]), (3, 7, [1, 4]),
             (4, 6, [2]), (4, 7, [3]), (4, 9, [1, 5]), (6, 11, [5]), (6, 11, [1]),
             (6, 13, [1, 7]), (5, 8, [3]), (1, 4, [2]), (12, 19, [7, 1])]
    ok = True
    for q, n, ks in table:
        g = gcd_list([q] + [n - k for k in ks])
        st = stabiliser_order(q, n, ks)
        prim = gcd_list([q, n] + ks)
        faithful = (gcd(g, n) == 1)
        ok &= (g == st) and (faithful == (prim == 1))
        print(f"  q={q:2d} n={n:2d} ks={ks}: g=gcd(q,{{n-k}})={g}, |Stab|={st}, "
              f"prim=gcd(q,n,{{k}})={prim}, faithful(gcd(g,n)=1)={faithful}")
    print("  g == |Stab| and faithful <=> primitive on all rows:", ok)

    # deck action identity: sigma_i^*(c) = zeta^{in} c + sum b_k (zeta^{ik}-zeta^{in}) w^k
    zeta = sp.symbols('zeta')
    bsym = sp.symbols('b1:6')
    q, n, i = 4, 7, 3
    beta = sum(bsym[k - 1] * w**k for k in range(1, 6))
    cc = w**n * y + beta
    lhs = cc.subs(w, zeta**i * w)
    rhs = zeta**(i * n) * cc + sum(bsym[k - 1] * (zeta**(i * k) - zeta**(i * n)) * w**k
                                   for k in range(1, 6))
    print("  deck-action identity (q,n,i)=(4,7,3):", sp.expand(lhs - rhs) == 0)

    # invariant-monomial bound: for random G_0-invariant P,Q the coefficient of
    # u^k c^0 in Jac vanishes for k < g (theorem: e >= g+1).
    import random
    random.seed(1)
    for (g, n) in [(2, 5), (3, 7), (3, 8), (4, 9), (5, 12)]:
        assert gcd(g, n) == 1
        mons = [(r, s) for r in range(0, 12) for s in range(0, 6) if (n * s - r) % g == 0]
        P = sum(random.randint(-3, 3) * u**r * c**s for r, s in mons)
        Q = sum(random.randint(-3, 3) * u**r * c**s for r, s in mons)
        J = sp.expand(sp.diff(P, u) * sp.diff(Q, c) - sp.diff(P, c) * sp.diff(Q, u))
        Jc0 = sp.Poly(J.subs(c, 0), u) if J.subs(c, 0) != 0 else None
        low = [k for k in range(g) if Jc0 is not None and Jc0.coeff_monomial(u**k) != 0]
        print(f"  g={g} n={n}: u^k c^0 coefficients of Jac for k<g all zero: {low == []}")


# ---------------------------------------------------------------- Part 2
def curve_multiplicity(res, curve):
    """Multiplicity of the irreducible factor `curve` in res (in Q[U,V])."""
    m = 0
    r = sp.Poly(res, U, V)
    cp = sp.Poly(curve, U, V)
    while True:
        qq, rem = sp.div(r, cp)
        if not rem.is_zero:
            return m, r.as_expr()
        r = qq
        m += 1


def analyse(name, P, Q, q, n, beta, curve, mu_expected=None):
    print(f"== Control {name}: F = ({P}, {Q}) ==")
    Jac = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    print("  Jac(F) =", sp.factor(Jac), " (constant:", Jac.is_number, ")")
    # nonproper set via leading coefficients of the two resultants
    Ry = sp.resultant(P - U, Q - V, y)
    Rx = sp.resultant(P - U, Q - V, x)
    lcx = sp.factor(sp.Poly(Ry, x).LC())
    lcy = sp.factor(sp.Poly(Rx, y).LC())
    print("  lc_x Res_y(P-U,Q-V) =", lcx)
    print("  lc_y Res_x(P-U,Q-V) =", lcy)
    # mu: x-degree of Res_y after removing factors free of U,V
    fac = sp.factor_list(Ry)
    spur = 0
    for f_, e_ in fac[1]:
        if not f_.has(U) and not f_.has(V):
            spur += sp.Poly(f_, x).degree() * e_
    mu = sp.Poly(Ry, x).degree() - spur
    print(f"  mu = deg_x Res_y - spurious = {sp.Poly(Ry, x).degree()} - {spur} = {mu}")
    # chart pullback
    theta_x = u**(-q)
    theta_y = u**n * (c - beta.subs(w, 1 / u))
    Pi1 = sp.expand(P.subs({x: theta_x, y: theta_y}))
    Pi2 = sp.expand(Q.subs({x: theta_x, y: theta_y}))
    def min_u_order(e_):
        pol = sp.Poly(sp.expand(e_ * u**60), u, c)
        return min(m[0] for m in pol.monoms()) - 60
    o1, o2 = min_u_order(Pi1), min_u_order(Pi2)
    print(f"  Pi = F o theta polynomial in (c,u): min u-orders {o1},{o2} ->", o1 >= 0 and o2 >= 0)
    print("  Pi(c,0) =", (Pi1.subs(u, 0), Pi2.subs(u, 0)))
    # curve check and residue degree f
    resc = sp.resultant(U - Pi1.subs(u, 0), V - Pi2.subs(u, 0), c)
    fdeg, rest = curve_multiplicity(sp.expand(resc), curve)
    ks = [k for k in range(1, 40) if beta.coeff(w, k) != 0]
    g = gcd_list([q] + [n - k for k in ks])
    print(f"  Res_c(U-Pi1(c,0), V-Pi2(c,0)) = const * curve^{fdeg}; leftover {rest}"
          f"  => deg(L_0 -> C) = {fdeg} = g*f, g = {g}, residue degree f = {fdeg // g}")
    # index alpha = ord_u of the curve equation pulled back
    pulled = sp.expand(curve.subs({U: Pi1, V: Pi2}))
    alpha = min_u_order(pulled)
    print(f"  alpha = ord_u( curve(Pi) ) = {alpha}")
    # chart Jacobian and its u-order along L_0
    JPi = sp.expand(sp.diff(Pi1, u) * sp.diff(Pi2, c) - sp.diff(Pi1, c) * sp.diff(Pi2, u))
    print(f"  ord_u Jac_(u,c)(Pi) = {min_u_order(JPi)}  (should be alpha-1 = {alpha-1});"
          f" Jac(Pi) = {sp.factor(JPi)}")
    print(f"  chart data (q,n,beta)=({q},{n},{beta}); g = gcd(q,{{n-k}}) = {g};"
          f" primitive = {gcd_list([q, n] + ks) == 1}; e_chart = n-q = {n-q};"
          f" ord_M(Jac F) = alpha+q-n = {alpha+q-n}")
    if g > 1:
        eta = sp.exp(2 * sp.pi * sp.I / g)
        inv1 = sp.simplify(sp.expand(Pi1.subs({c: eta**n * c, u: eta**(-1) * u}, simultaneous=True) - Pi1))
        inv2 = sp.simplify(sp.expand(Pi2.subs({c: eta**n * c, u: eta**(-1) * u}, simultaneous=True) - Pi2))
        print(f"  G_0-invariance of Pi under (c,u)->(eta^n c, eta^-1 u): {inv1 == 0 and inv2 == 0};"
              f" quotient type 1/{g}(1, {(-(n-q)) % g}) at the image of (c,u)=(0,0)")
    print(f"  Pi(0,0) = {(Pi1.subs({c: 0, u: 0}), Pi2.subs({c: 0, u: 0}))}; "
          f"branch of C there: d/dc Pi(c,0) at 0 = "
          f"{(sp.diff(Pi1.subs(u, 0), c).subs(c, 0), sp.diff(Pi2.subs(u, 0), c).subs(c, 0))}")
    if mu_expected is not None:
        print("  mu as expected:", mu == mu_expected)
    return dict(mu=mu, f=fdeg // g, alpha=alpha, g=g, lcx=lcx, lcy=lcy)


def part2():
    print("== Part 2: non-Keller controls ==")
    e = 2
    g1 = x**(e + 1) * y + x
    # A: residue degree 2 over the SMOOTH curve V = U^3, Y smooth (q=1)
    analyse("A", g1**2 + y, g1**6, 1, e + 1, w, V - U**3)
    # B: singular Y (A_1) over the SMOOTH curve V = U^3, f = 2, gcd(g,alpha) = 2
    H = x**2 * y + 1
    analyse("B", x * H**2 + y, x**3 * H**6, 2, 5, w, V - U**3)
    # C: singular Y (A_1) over the (2,3) cusp, f = 1, alpha = 3, gcd(g,alpha)=1
    analyse("C", x**2 * H**4 + y, x**3 * H**6 + H**3, 2, 5, w, V**2 - U**3)
    # D: singular Y (A_1), alpha = 2 = g: violates g <= alpha-1
    analyse("D", x**2 * H**4 + y, x**3 * H**6 + H**2, 2, 5, w, V**2 - U**3)
    # E: the reviewed non-Keller F_2 of R1-embedding (f = 1, Y smooth) for calibration
    analyse("E(F_2)", g1**2 + y, g1**3, 1, e + 1, w, V**2 - U**3, mu_expected=9)


if __name__ == '__main__':
    part1()
    part2()
