#!/usr/bin/env python3
"""Exact scoped replay of the [3,2,1] exceptional double-zero staircase."""
from __future__ import annotations

import contextlib
import io
import runpy

import sympy as sp


HERE = __file__.rsplit("/", 1)[0]
BASE = HERE + "/check_triple_root_3_2_1_double_root_partial.py"

# Reuse the already checked literal packet-13 reconstruction and smooth-branch
# engine from note 19; extend that exact source family only through g10.
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(BASE)

t = D["t"]
c, h, q, b = D["c"], D["h"], D["q"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
smooth_branch = D["smooth_branch"]

# The [3,2,1] partition also requires d-a=h+q != 0.  Recheck the remaining
# simple-root unit here because the final budget is I_a+I_c+I_d.
u, a, d = D["u"], D["a"], D["d"]
A_global = D["A_global"]
assert sp.factor(sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q ** 2) == 0
assert sp.expand(A_global.subs(u, d)) == 0

g_raw = smooth_branch(b * t**2, d0 - b * (c + t), 10)
forced = {C0: 0, d0: b * c, C1: 2 * h**3 * q}
g = {n: sp.factor(g_raw[n].subs(forced)) for n in range(2, 11)}
assert all(g[n] == 0 for n in (2, 3, 4, 5))

P6 = -b**2 + 4 * c**2 * h**3 * q * (2 * c - 3 * h + q)
assert sp.factor(g[6] - P6 / (2 * h**3 * q)) == 0

P7 = (
    -2 * C2 * h**3 * q
    - b**2
    + 4 * c**3 * h**3 * q
    - 6 * c**2 * h**4 * q
    + 2 * c**2 * h**3 * q**2
    - 4 * h**6 * q
    + 12 * h**5 * q**2
)
assert sp.factor(g[7] - 3 * b * P7 / (4 * h**6 * q**2)) == 0
C2_solution = sp.solve(sp.Eq(P7, 0), C2, dict=True)[0][C2]


def numerator_after_C2(expr):
    return sp.together(expr.subs(C2, C2_solution)).as_numer_denom()[0]


def reduce_P6(expr):
    return sp.factor(
        sp.Poly(expr, b, domain=sp.QQ[c, h, q]).rem(
            sp.Poly(P6, b, domain=sp.QQ[c, h, q])
        ).as_expr()
    )


R8 = reduce_P6(numerator_after_C2(g[8]))
R9 = reduce_P6(numerator_after_C2(g[9]))
L8 = -2 * c * h + 6 * c * q + 3 * h**2 - 11 * h * q + 3 * q**2
L9 = (
    -6 * c**2 * h
    + 18 * c**2 * q
    + 9 * c * h**2
    - 30 * c * h * q
    + 9 * c * q**2
    - 6 * h**2 * q
    + 2 * h * q**2
)
assert sp.factor(R8 - 16 * c**2 * h**8 * q**2 * L8) == 0
assert sp.factor(R9 - 40 * b * c * h**8 * q**2 * L9) == 0

x, y = sp.symbols("x y")
l8 = -2 * x + 6 * x * y + 3 - 11 * y + 3 * y**2
l9 = -6 * x**2 + 18 * x**2 * y + 9 * x - 30 * x * y + 9 * x * y**2 - 6 * y + 2 * y**2
Q = (
    36 * x**3 * y
    - 12 * x**3
    + 18 * x**2 * y**2
    - 57 * x**2 * y
    + 18 * x**2
    + 6 * x * y**2
    - 18 * x * y
    - 6 * y**2
    + 3 * y
    - 1
)
GB = sp.groebner([l8, l9], x, y, order="lex", domain=sp.QQ)
reduced_Q = sp.factor(GB.reduce(Q)[1])
assert sp.factor(reduced_Q + 6 * y**2 - 3 * y + 1) == 0
assert sp.gcd(
    sp.Poly(3 * y**2 - 7 * y + 3, y, domain=sp.QQ),
    sp.Poly(-6 * y**2 + 3 * y - 1, y, domain=sp.QQ),
).degree() == 0

R10 = reduce_P6(numerator_after_C2(g[10]))
Q_raw = (
    36 * c**3 * q
    - 12 * c**3 * h
    + 18 * c**2 * q**2
    - 57 * c**2 * h * q
    + 18 * c**2 * h**2
    + 6 * c * h * q**2
    - 18 * c * h**2 * q
    - 6 * h**2 * q**2
    + 3 * h**3 * q
    - h**4
)
assert sp.factor(
    R10 - 96 * c**2 * h**11 * q**3 * (2 * c - 3 * h + q) * Q_raw
) == 0

# On P6=0, the factor 2c-3h+q cannot vanish when b!=0.
assert sp.factor(P6.subs(2 * c - 3 * h + q, 0) + b**2) == 0

print("PASS R29 [3,2,1] C1=2*h^3*q exceptional staircase")
print("g6=P6/(2*h^3*q); g7 solves C2 uniquely")
print("P6-reduced g8/g9 force l8=l9=0")
print("P6-reduced g10 leaves Q coprime to the l8,l9 quotient")
print("legal exceptional double-zero contribution: I_c <= 10")
print("simple root d: F(0,d)=A0'(d)=(h+q)^3*q^2 is a unit; I_d=0")
print("with triple root B(a)!=0: coupled total <= 12 < 24")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] chart only")
