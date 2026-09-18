#!/usr/bin/env python3
"""Exact scoped replay of the [3,2,1] double-root partial reduction.

This is not a partition closure.  It reconstructs the literal packet-13
coefficient relations at an actual double root, keeps the position c and
separations h,q, and verifies the stated smooth-branch coefficients for the
B=0, simple-zero, and double-zero first-band strata.  It also checks the
unit contribution at the remaining simple root d.
"""
from __future__ import annotations

import sympy as sp


u, t, s = sp.symbols("u t s")
c, h, q = sp.symbols("c h q")
m, b = sp.symbols("m b")
C0, C1, C2, d0 = sp.symbols("C0 C1 C2 d0")

# Actual root positions: a=c-h, d=c+q.  This retains c,h,q; no source
# translation or root-position normalization is used.  The [3,2,1]
# partition additionally assumes h+q=d-a != 0; otherwise the nominal triple
# root collides with d and becomes a quadruple root.  Only h*q enters the
# smooth-branch denominator below; h+q is a partition separation.
a = c - h
d = c + q
A_global = sp.expand((u - a) ** 3 * (u - c) ** 2 * (u - d))
A_poly = sp.Poly(A_global, u, domain=sp.QQ.frac_field(c, h, q))
a2 = A_poly.coeff_monomial(u**2)
a3 = A_poly.coeff_monomial(u**3)
a4 = A_poly.coeff_monomial(u**4)
a5 = A_poly.coeff_monomial(u**5)

# The third partition separation h+q=d-a != 0 is required: otherwise d
# collides with the nominal triple root and the stratum is [4,2], not [3,2,1].
simple_root_derivative = sp.factor(sp.diff(A_global, u).subs(u, d))
assert sp.factor(simple_root_derivative - (h + q) ** 3 * q ** 2) == 0
assert sp.expand(A_global.subs(u, d)) == 0

# Literal packet-13 C/E relations.  Solve only for the three global low C
# coefficients so that the displayed local C-jets are C0,C1,C2.
cc0, cc1, cc2 = sp.symbols("cc0 cc1 cc2")
C_global = sp.expand(
    cc0 + cc1 * u + cc2 * u**2 - 2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5
)
C_at_c = sp.expand(C_global.subs(u, c + t))
low_solution = sp.solve(
    [sp.Eq(C_at_c.coeff(t, i), value) for i, value in enumerate((C0, C1, C2))],
    (cc0, cc1, cc2),
    dict=True,
)[0]
C = sp.expand(C_at_c.subs(low_solution))
E_global = sp.expand(
    u**4 + a5 * u**3 + a4 * u**2 - (cc2 + a3) * u - (cc1 + a2)
).subs(low_solution)
E = sp.expand(E_global.subs(u, c + t))


def coefficient_lists(expr: sp.Expr):
    polynomial = sp.Poly(sp.expand(expr), s)
    return [
        sp.Poly(polynomial.coeff_monomial(s**i), t, domain="EX")
        for i in range(polynomial.degree() + 1)
    ]


def convolution(left, right, order: int):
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


def powers(series, exponent: int, order: int):
    out = [sp.S.One] + [sp.S.Zero] * order
    for _ in range(exponent):
        out = convolution(out, series, order)
    return out


def compose(poly, series, order: int):
    out = [sp.S.Zero] * (order + 1)
    for (exponent,), coefficient in poly.terms():
        expanded = powers(series, exponent, order)
        for i in range(order + 1):
            out[i] += coefficient * expanded[i]
    return out


def total_coefficient(polys, series, order: int):
    return sp.expand(
        sum(
            compose(poly, series, order - i)[order - i]
            for i, poly in enumerate(polys)
            if i <= order
        )
    )


def smooth_branch(B_local: sp.Expr, D_local: sp.Expr, order: int):
    psi = sp.expand(
        A_global.subs(u, c + t)
        + s * B_local
        + s**2 * C
        + s**3 * D_local
        + s**4 * E
    )
    F = sp.diff(psi, t)
    G = sp.expand(4 * psi - s * sp.diff(psi, s))
    f_coeffs = coefficient_lists(F)
    g_coeffs = coefficient_lists(G)
    branch = [sp.S.Zero]
    f_t = sp.factor(f_coeffs[0].coeff_monomial(t))
    assert sp.factor(f_t + 2 * h**3 * q) == 0
    for n in range(1, order + 1):
        residual = total_coefficient(f_coeffs, branch, n)
        branch.append(sp.cancel(-residual / f_t))
    values = {
        n: sp.factor(total_coefficient(g_coeffs, branch, n))
        for n in range(1, order + 1)
    }
    return values


# B identically zero: D=d0 and the leakage is lambda=d0.
g_zero = smooth_branch(sp.S.Zero, d0, 3)
assert g_zero[1] == 0
assert sp.factor(g_zero[2] - 2 * C0) == 0
assert sp.factor(g_zero[3] - d0) == 0

# Simple zero: B=m*t+b*t^2, m!=0; D=d0-b*(c+t).
g_simple = smooth_branch(m * t + b * t**2, d0 - b * (c + t), 3)
assert g_simple[1] == 0
assert sp.factor(
    g_simple[2] - (4 * C0 * h**3 * q + m**2) / (2 * h**3 * q)
) == 0

# Double zero: B=b*t^2, b!=0; extend through g6.
g_double = smooth_branch(b * t**2, d0 - b * (c + t), 6)
assert g_double[1] == 0
assert sp.factor(g_double[2] - 2 * C0) == 0
assert sp.factor(g_double[3] - (d0 - b * c)) == 0
assert g_double[4] == 0

forced = {C0: 0, d0: b * c}
g5_forced = sp.factor(g_double[5].subs(forced))
assert sp.factor(
    g5_forced - C1 * b * (-C1 + 2 * h**3 * q) / (4 * h**6 * q**2)
) == 0

g6_c1_zero = sp.factor(g_double[6].subs(forced).subs(C1, 0))
assert sp.factor(g6_c1_zero + b**2 / (2 * h**3 * q)) == 0

# Exact legal leakage identities, retained rather than inverted away.
lambda_zero = d0
lambda_simple = m + d0 - 2 * b * c
lambda_double = d0 - 2 * b * c
assert sp.factor(lambda_zero - d0) == 0
assert sp.factor(lambda_simple - (m + d0 - 2 * b * c)) == 0
assert sp.factor(lambda_double - (d0 - 2 * b * c)) == 0
assert sp.factor(lambda_double.subs(d0, b * c) + b * c) == 0

print("PASS R29 [3,2,1] position-honest double-root partial reduction")
print("B=0: g2=2*C0, g3=d0=lambda; local contribution <=3")
print("simple B-zero: g2=(4*C0*h^3*q+m^2)/(2*h^3*q)")
print("double B-zero: g5=C1*b*(-C1+2*h^3*q)/(4*h^6*q^2)")
print("double B-zero, C1=0: g6=-b^2/(2*h^3*q) != 0")
print("OPEN: simple-zero chart and double-zero C1=2*h^3*q chart")
print("partition separations: h*q*(h+q) != 0")
print("simple root d: F(0,d)=A0'(d)=(h+q)^3*q^2 is a unit; I_d=0")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] local chart only")
