#!/usr/bin/env python3
"""Exact small-m checks for the all-row arbitrary-jet eliminant formulas."""

import sympy as sp

k, s, t, X, Y, A, B = sp.symbols("k s t X Y A B")
a = sp.Rational(-4, 27)
p = k * (3 * k - 2)
v = k**2 * (k - 1)

for m in (2, 3):
    S = (3 * k + 1) / 4 * sum((v / a) ** r for r in range(m))
    q = (k - 1) * S
    H0 = sp.resultant(A - p, B - q, k)
    _, H = sp.Poly(H0, A, B, domain=sp.QQ).primitive()
    D = 3 * m - 1
    assert sp.degree(q, k) == D
    assert sp.degree(H, A) == D
    Hexpr = H.as_expr()
    assert sp.Poly(Hexpr, A, B).coeff_monomial(A**D).is_Rational
    assert sp.Poly(Hexpr, A, B).coeff_monomial(A**D) != 0
    assert sp.factor(Hexpr.subs({A: 0, B: 0})) != 0

    Phi = sp.cancel(s**D * Hexpr.subs({A: X / s, B: s**2 * Y}))
    Phi = sp.Poly(sp.expand(Phi), s, X, Y).as_expr()
    assert sp.Poly(Phi, s, X, Y).coeff_monomial(X**D) != 0
    assert sp.Poly(Phi, s, X, Y).coeff_monomial(X**D) == sp.Poly(
        Phi, s, X, Y
    ).coeff_monomial(s**0 * X**D)
    boundary = sp.Poly(sp.expand(Phi.subs(X, 0)), s)
    assert boundary.nth(D) != 0
    assert all(boundary.nth(i) == 0 for i in range(D))

    kk = 1 + s**2 * t
    P = s * p.subs(k, kk)
    Q = t * S.subs(k, kk)
    J = sp.factor(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s))
    expected = 1 - (m + 1) * (v.subs(k, kk) / a) ** m
    assert sp.factor(J - expected) == 0
    assert sp.series(J - 1, s, 0, 2 * m).removeO() == 0
    print(f"m={m}: D={D}, d0~X^{D}, first boundary index={D}, J=1+O(s^{2*m})")
