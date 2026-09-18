#!/usr/bin/env python3
"""Exact scoped replay for the [4,2] distribution with B double at the other root."""
from __future__ import annotations

import sympy as sp


t, ss, u = sp.symbols("t ss u")
c, h, b = sp.symbols("c h b")
c0, c1, c2, d0 = sp.symbols("c0 c1 c2 d0")

# Position-honest [4,2] face: a=c-h is the fourfold root and c is the
# separate double root.  B=b*(u-c)^2 is the omitted vanishing distribution.
a = c - h
A0 = sp.expand((u - a) ** 4 * (u - c) ** 2)
B0 = sp.expand(b * (u - c) ** 2)
coeffs = list(reversed(sp.Poly(A0, u).all_coeffs()))
a0, a1, a2, a3, a4, a5 = coeffs[:6]
C0 = c0 + c1 * u + c2 * u**2 - 2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5
D0 = d0 - b * u
E0 = u**4 + a5 * u**3 + a4 * u**2 - (c2 + a3) * u - (c1 + a2)
Psi = sp.expand(A0 + ss * B0 + ss**2 * C0 + ss**3 * D0 + ss**4 * E0)
Psi_local = sp.expand(Psi.subs(u, t + c))
F = sp.expand(sp.diff(Psi_local, t))
G = sp.expand(4 * Psi_local - ss * sp.diff(Psi_local, ss))


def coefficient_lists(expr):
    poly = sp.Poly(sp.expand(expr), ss)
    return [sp.Poly(poly.coeff_monomial(ss**i), t, domain="EX")
            for i in range(poly.degree() + 1)]


def convolution(left, right, order):
    out = [sp.S.Zero] * (order + 1)
    for i, x in enumerate(left):
        if x == 0:
            continue
        for j, y in enumerate(right):
            if i + j > order:
                break
            if y != 0:
                out[i + j] += x * y
    return out


def powers(series, exponent, order):
    out = [sp.S.One] + [sp.S.Zero] * order
    for _ in range(exponent):
        out = convolution(out, series, order)
    return out


def compose(poly, series, order):
    out = [sp.S.Zero] * (order + 1)
    for (exponent,), coefficient in poly.terms():
        expanded = powers(series, exponent, order)
        for i in range(order + 1):
            out[i] += coefficient * expanded[i]
    return out


def total_coefficient(polys, series, order):
    return sp.expand(sum(
        compose(poly, series, order - i)[order - i]
        for i, poly in enumerate(polys) if i <= order
    ))


F_coeffs = coefficient_lists(F)
G_coeffs = coefficient_lists(G)

# F_t(0,0)=2h^4, so F=0 is a unique smooth graph t=t(ss) on h!=0.
branch = [sp.S.Zero]
for order in range(1, 10):
    residual = total_coefficient(F_coeffs, branch, order)
    branch.append(sp.factor(-residual / (2 * h**4)))

g = {order: sp.factor(total_coefficient(G_coeffs, branch, order))
     for order in range(1, 10)}

assert sp.factor(g[2] + 2 * (20 * c**5 - 32 * c**4 * h + 12 * c**3 * h**2
                              - c**2 * c2 - c * c1 - c0)) == 0
assert sp.factor(g[3] - (d0 - b * c)) == 0
assert g[4] == 0

X = 52 * c**4 - 88 * c**3 * h + 36 * c**2 * h**2 - 2 * c * c2 - c1
assert sp.factor(g[5] + b * X * (X - 2 * h**4) / (4 * h**8)) == 0

C0_on_g2 = 20 * c**5 - 32 * c**4 * h + 12 * c**3 * h**2 - c**2 * c2 - c * c1
c1_X0 = 2 * c * (26 * c**3 - 44 * c**2 * h + 18 * c * h**2 - c2)
c1_X2 = 52 * c**4 - 88 * c**3 * h + 36 * c**2 * h**2 - 2 * c * c2 - 2 * h**4

# X=0: after the necessary g2=g3=g5=0 conditions, g6 is nonzero.
g6_X0 = sp.factor(g[6].subs(c0, C0_on_g2).subs(c1, c1_X0).subs(d0, b * c))
assert sp.factor(g6_X0 - b**2 / (2 * h**4)) == 0

# X=2h^4: only the further locus R=0 can kill g6.
R = b**2 + 8 * c**3 * h**4 - 16 * c**2 * h**5
g6_X2 = sp.factor(g[6].subs(c0, C0_on_g2).subs(c1, c1_X2).subs(d0, b * c))
assert sp.factor(g6_X2 - R / (2 * h**4)) == 0

# Reduce a polynomial in b modulo the legal exceptional equation R=0.
def reduce_R(expr, relation=R):
    numerator, denominator = sp.fraction(sp.factor(expr))
    remainder = sp.Poly(sp.expand(numerator), b, domain="EX").rem(
        sp.Poly(relation, b, domain="EX")
    ).as_expr()
    return sp.factor(remainder / denominator)


c2_Y0 = 36 * c**3 - 68 * c**2 * h + 36 * c * h**2 - 8 * h**3
g7_X2 = g[7].subs(c0, C0_on_g2).subs(c1, c1_X2).subs(d0, b * c)
assert sp.factor(reduce_R(g7_X2)
                 + 3 * b * (36 * c**3 - 68 * c**2 * h + 36 * c * h**2 - c2 - 8 * h**3)
                 / (2 * h**4)) == 0

# On R=0 and Y=0, g8 reduces to 4c^2(8c-17h)/h.  The legal leakage scalar
# on g3=0 is lambda=d0-2bc=-bc, so c!=0 whenever lambda!=0 and b!=0.
g8_X2 = (g[8].subs(c0, C0_on_g2).subs(c1, c1_X2)
         .subs(c2, c2_Y0).subs(d0, b * c))
assert sp.factor(reduce_R(g8_X2) - 4 * c**2 * (8 * c - 17 * h) / h) == 0

# The only remaining possibility is 8c=17h.  The ninth coefficient is then
# a nonzero multiple of b/h^2.
g9_last = (g[9].subs(c0, C0_on_g2).subs(c1, c1_X2)
           .subs(c2, c2_Y0).subs(d0, b * c)
           .subs(c, sp.Rational(17, 8) * h))
R_last = sp.factor(R.subs(c, sp.Rational(17, 8) * h))
assert sp.factor(reduce_R(g9_last, R_last)
                 - sp.Rational(1105, 128) * b / h**2) == 0

print("PASS [4,2] other-double-root distribution: local contribution <=9")
print("legal branch: h*b!=0 and lambda=d0-2*b*c; with g3=0, lambda=-b*c")
print("fourfold root has B(a)=b*h^2!=0 and contributes 3; coupled total <=12<24")
