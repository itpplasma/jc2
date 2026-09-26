#!/usr/bin/env python3
"""Exact rational-arithmetic reconstruction of the signed-valuation control."""

import sympy as s

x, y, t, w = s.symbols("x y t w")
D = x**3 * y**2
txy = x * y
e1 = s.cancel(D * (D - 1) / txy)
a = s.cancel(D * (D - 1) / txy**2 - D**2 * (D - 1)**2 / txy**3)
b = s.cancel(-D**2 * (D - 1)**2 / txy**3 + D**2 * (D - 1)**3 / txy**4)
assert all(s.denom(v) == 1 for v in (e1, a, b))
u0, u1 = s.expand(a + b + e1), s.expand(b)
P = s.expand(u0**2 + u1**2 + e1)
Q = s.expand(u0**3 - s.Rational(3, 4) * u0 + u1**3 + s.Rational(3, 4) * u1)
G = s.Poly(s.expand(Q**2 - P * (P + 1)**2), x, y)


def chart_boundary(expr, i):
    D_i = 1 + t**2 * w if i == 0 else 1 + t + t**2 * w
    return s.cancel(expr.subs({x: D_i / t**2, y: t**3 / D_i})).subs(t, 0)


def t_order(expr, i):
    D_i = 1 + t**2 * w if i == 0 else 1 + t + t**2 * w
    pulled = s.cancel(expr.subs({x: D_i / t**2, y: t**3 / D_i}))
    num, den = s.fraction(pulled)

    def order(poly):
        return min(power[0] for power, coeff in s.Poly(s.expand(poly), t).terms() if coeff != 0)

    return order(num) - order(den)


assert chart_boundary(P, 0) == w**2
assert chart_boundary(Q, 0) == w**3 - s.Rational(3, 4) * w
assert chart_boundary(P, 1) == w**2 + 1
assert chart_boundary(Q, 1) == w**3 + s.Rational(3, 4) * w

factorization = s.factor_list(G.as_expr(), x, y)
assert factorization[0] == -s.Rational(1, 16)
factors = {s.Poly(f, x, y): m for f, m in factorization[1]}
assert len(factors) == 3
assert factors[s.Poly(x, x, y)] == 2
assert factors[s.Poly(x**3 * y**2 - 1, x, y)] == 1
residual = next(f.as_expr() for f in factors if s.degree(f, x) == 61)
assert len(s.Poly(residual, x, y).terms()) == 267
assert [t_order(x, i) for i in (0, 1)] == [-2, -2]
assert [t_order(x**3 * y**2 - 1, i) for i in (0, 1)] == [2, 1]
assert [t_order(residual, i) for i in (0, 1)] == [2, 3]

J = s.diff(P, x) * s.diff(Q, y) - s.diff(P, y) * s.diff(Q, x)
assert J.subs({x: 0, y: 0}) == 0

print("boundary maps: verified exactly")
print("G factorization over QQ: -1/16 * x^2 * (x^3*y^2-1) * R")
print("R bidegree:", s.degree(residual, x), s.degree(residual, y))
print("R nonzero terms:", len(s.Poly(residual, x, y).terms()))
print("J(P,Q)(0,0):", J.subs({x: 0, y: 0}))
print("signed valuations: x=(-2,-2), D-1=(2,1), R=(2,3)")
