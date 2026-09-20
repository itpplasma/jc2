#!/usr/bin/env python3
"""Exact n=1 checks for B0/49's all-n polynomial control."""

import sympy as sp

x, y = sp.symbols("x y")
f = x**12 * y**2 / 4 - (1 - x**2) ** 3
A = x**10 * y**2 / 4 + 3 - 3*x**2 + x**4
n = 1
B = sp.expand(A * sum((-f) ** j for j in range(n + 1)) - 1)
h = sp.expand(4 ** (n + 1) * x * y**2 * f ** (n + 1))
a = sp.expand(B + h)
b = sp.expand(-x**3 * y / 2 + h)
P = sp.expand(h**2 + a)
Q = sp.expand(h**3 + sp.Rational(3, 2) * h * a + b)
T = sp.expand(Q**2 - P**3)
J = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def divisible(g, divisor):
    return sp.rem(sp.Poly(g, x, y), sp.Poly(divisor, x, y)).is_zero


def bidegree(g):
    poly = sp.Poly(g, x, y)
    return poly.degree(x), poly.degree(y)


assert sp.expand(x**2 * A - (1 + f)) == 0
assert bidegree(P) == (50, 12)
assert bidegree(Q) == (75, 18)
assert bidegree(T) == (100, 24)
assert sp.Poly(T, x, y).coeff_monomial(x**100 * y**24) == sp.Rational(5, 4)
assert divisible(T, f)
assert divisible(J - 1, f)
Hf = sp.cancel(T / f)
assert sp.denom(Hf) == 1
assert divisible(sp.expand(x**6 * Hf - 1), f)
assert J.subs({x: 0, y: 0}) == 0

# Independent squarefreeness check for the full n=1 cancellation.
g = sp.gcd(sp.Poly(T, x, y), sp.Poly(sp.diff(T, x), x, y))
g = sp.gcd(g, sp.Poly(sp.diff(T, y), x, y))
assert g.total_degree() == 0

print("PASS arbitrary-jet adjunction control n=1")
print("bidegrees P,Q,T:", bidegree(P), bidegree(Q), bidegree(T))
print("T northeast coefficient:", sp.Poly(T, x, y).coeff_monomial(x**100 * y**24))
print("global Jacobian at origin:", J.subs({x: 0, y: 0}))
