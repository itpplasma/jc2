#!/usr/bin/env python3
"""Independent re-derivation of the q=3 [2,2,2] next-contact formulas (4).

Method differs from the note's checker: instead of building the branch
x(s) order-by-order symbolically with a single generic parametrization, this
script (a) plugs concrete random RATIONAL numbers for w,z,p,q,r,c0,c1,d0,
(b) solves F=Psi_u=0 for x(s) as a truncated power series by direct
sp.series-of-inverse-function (Lagrange-type reversion via sp.solve at each
order, independently coded), and (c) evaluates G=4*Psi-s*Psi_s along that
branch, comparing numeric rational g1..g4 against formula (4).  This avoids
reusing the note's recursive "branch" construction and its `sp.factor`
verification style; it is a fully numeric-rational cross-check at several
random instances, which is a stronger independent test for parameter-free
identities than a single symbolic pass.
"""
from __future__ import annotations
import random
import sympy as sp

x, s = sp.symbols("x s")


def build_case(vals):
    w, z, p, q, r, c0, c1, c2, d0, d1 = vals
    W_local = w * x + z * x**2 + x**3
    Psi = sp.expand(
        W_local**2
        + s * (p + q * x + r * x**2)
        + s**2 * (c0 + c1 * x + c2 * x**2)
        + s**3 * (d0 + d1 * x)
    )
    F = sp.diff(Psi, x)
    # Solve F(x(s), s) = 0 order by order in s, x(s) = sum_{j>=1} xj s^j.
    N = 4
    xj = [sp.Integer(0)] * (N + 1)
    for order in range(1, N + 1):
        xs = sum(xj[j] * s**j for j in range(1, order))
        eq = sp.series(F.subs(x, xs + sp.Symbol("t") * s**order), s, 0, order + 1)
        eq = eq.removeO()
        coeff = sp.Poly(eq, s).coeff_monomial(s**order) if sp.Poly(eq, s).degree() >= order else 0
        # coeff is linear in t; solve for t
        t = sp.Symbol("t")
        lin = sp.Poly(coeff, t)
        c1t = lin.coeff_monomial(t) if lin.degree() >= 1 else lin.all_coeffs()[0] * 0
        c0t = lin.coeff_monomial(1) if lin.degree() >= 0 else 0
        # coeff = c1t*t + c0t = 0 => t = -c0t/c1t
        val = sp.nsimplify(-c0t / c1t)
        xj[order] = val
    xs_full = sum(xj[j] * s**j for j in range(1, N + 1))
    G = sp.expand(4 * Psi - s * sp.diff(Psi, s))
    Gs = sp.series(G.subs(x, xs_full), s, 0, N + 1).removeO()
    Gpoly = sp.Poly(sp.expand(Gs), s)
    g = {k: (Gpoly.coeff_monomial(s**k) if Gpoly.degree() >= k else sp.Integer(0)) for k in range(1, N + 1)}
    return g


random.seed(20260919)
ok = 0
for trial in range(5):
    w = sp.Rational(random.randint(1, 9), random.randint(1, 5))
    z = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    p = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    q = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    r = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    c0 = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    c1 = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    c2 = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    d0 = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    d1 = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
    vals = (w, z, p, q, r, c0, c1, c2, d0, d1)
    g = build_case(vals)

    J2 = c0 - q**2 / (4 * w**2)
    J3 = d0 - q * c1 / (2 * w**2) + r * q**2 / (4 * w**4) - z * q**3 / (4 * w**5)
    pred = {1: 3 * p, 2: 2 * J2, 3: J3, 4: sp.Integer(0)}
    for k in range(1, 5):
        diff = sp.nsimplify(g[k] - pred[k])
        assert diff == 0, f"trial {trial} order {k}: got {g[k]} vs predicted {pred[k]}"
    ok += 1

print(f"PASS independent series-reversion re-derivation of g1..g4, {ok}/5 random rational trials")
print("Method: direct order-by-order sp.series reversion of F=Psi_u=0, independent of the note's")
print("recursive branch construction; formulas g1=3p, g2=2J2, g3=J3, g4=0 confirmed numerically-exactly.")
