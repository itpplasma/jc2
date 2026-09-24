#!/usr/bin/env python3
"""Exact symbolic replay of the two-curve coefficient identities."""
import sympy as sp

x, y, t = sp.symbols("x y t", nonzero=True)
c0, c1, a0, a1 = sp.symbols("c0 c1 a0 a1", nonzero=True)
s = x**3 * y**2
e0 = (s - c1) / (c0 - c1)
e1 = (s - c0) / (c1 - c0)
u0 = a0 + c0 * y
u1 = a1 + c1 * y
P0 = sp.expand(e0 * u0**2 + e1 * u1**2)
Q0 = sp.expand(e0 * (u0**3 + u0) + e1 * (u1**3 + u1))
Theta = (s - c0) * (s - c1)

def jac(f, g):
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)

for i, (c, a, other) in enumerate(((c0, a0, c1), (c1, a1, c0))):
    sub = {x: c / t**2, y: t**3 / c}
    u = a + t**3
    assert sp.factor(P0.subs(sub) - u**2) == 0
    assert sp.factor(Q0.subs(sub) - (u**3 + u)) == 0

    C1 = sp.factor(jac(Theta, Q0).subs(sub))
    C2 = sp.factor(jac(P0, Theta).subs(sub))
    expected1 = sp.factor(3 * c**2 * (c - other) / (c / t**2) * (3 * u**2 + 1))
    expected2 = sp.factor(-6 * c**2 * (c - other) / (c / t**2) * u)
    assert sp.factor(C1 - expected1) == 0
    assert sp.factor(C2 - expected2) == 0
    unit = sp.factor(
        (x / (3 * c**2 * (c - other)) * jac(Theta, Q0)
         + x * (a + c * y) / (2 * c**2 * (c - other)) * jac(P0, Theta)).subs(sub)
    )
    assert sp.factor(unit - 1) == 0

h = x**3 * y**2 - 1
u = y + a0
P = u**2 + x * h / 3
Q = u**3 + u + x * u * h / 2
J = sp.factor(jac(P, Q))
assert sp.factor(J - (4 * x**3 * y**2 - 1) * (x**4 * y**2 - x + 2) / 6) == 0
assert sp.factor(J - 1 - h * (4 * x**4 * y**2 - x + 8) / 6) == 0
print("PASS: both restrictions, both component coefficient pairs, both unit identities, and the one-curve Jacobian control")
