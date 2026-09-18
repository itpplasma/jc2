#!/usr/bin/env python3
"""Exact g6/g7 filter for the [3,2,1] simple-zero chart.

The checker keeps the two legal pivot strata explicit.  It verifies the
generic H5!=0 cleared residual fingerprints and gcds, and the first exact
H5=0 equation plus the nonzero quadratic C2 pivot at g6.  It is not a
closure checker.
"""
from __future__ import annotations

import contextlib
import io
import runpy

import sympy as sp


HERE = __file__.rsplit("/", 1)[0]
BASE = HERE + "/check_triple_root_3_2_1_double_root_partial.py"
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(BASE)

u, t, s = D["u"], D["t"], D["s"]
c, h, q = D["c"], D["h"], D["q"]
m, b = D["m"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global = D["A_global"]
smooth_branch = D["smooth_branch"]

# Partition check at the remaining simple root; h+q is not a Hensel divisor.
d = D["d"]
assert sp.factor(sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2) == 0
assert sp.expand(A_global.subs(u, d)) == 0

g = smooth_branch(m * t + b * t**2, d0 - b * (c + t), 7)
C0_forced = -m**2 / (4 * h**3 * q)
N3 = (
    -4 * C1 * h**4 * m * q**2
    + 8 * b * c * h**7 * q**3
    - 2 * b * h * m**2 * q
    - 8 * d0 * h**7 * q**3
    - h * m**3
    + 3 * m**3 * q
)
d0_forced = sp.factor(
    -C1 * m / (2 * h**3 * q)
    + b * c
    - b * m**2 / (4 * h**6 * q**2)
    - m**3 / (8 * h**6 * q**3)
    + 3 * m**3 / (8 * h**7 * q**2)
)
assert sp.factor(g[2].subs(C0, C0_forced)) == 0
assert sp.factor(g[3] + N3 / (8 * h**7 * q**3)) == 0
assert sp.factor(g[3].subs(d0, d0_forced)) == 0

# Force g2=g3=0, then regard g5,g6,g7 as numerator polynomials in C2.
forced_d = sp.together(g[5].subs(d0, d0_forced))
M5, den5 = forced_d.as_numer_denom()
P5 = sp.Poly(sp.expand(M5), C2, domain=sp.QQ.frac_field(C1, b, c, h, q, m))
assert P5.degree() == 1
K5 = sp.factor(P5.coeff_monomial(C2))
R5_0 = sp.factor(P5.coeff_monomial(1))
H5 = (
    -4 * C1 * h**4 * q**2
    - 4 * b * h * m * q
    + 4 * h**7 * q**3
    - 3 * h * m**2
    + 9 * m**2 * q
)
assert sp.factor(K5 - 16 * h**5 * m * q**3 * H5) == 0
assert sp.factor(den5 - 128 * h**15 * q**7) == 0

variables = (C1, b, c, h, q, m)
post5 = {}
for index, expected_den in ((6, 256 * h**19 * q**9), (7, 1024 * h**23 * q**11)):
    numerator, denominator = sp.together(g[index].subs(d0, d0_forced)).as_numer_denom()
    assert sp.factor(denominator - expected_den) == 0
    post5[index] = sp.Poly(
        sp.expand(numerator),
        C2,
        domain=sp.QQ.frac_field(C1, b, c, h, q, m),
    )
    assert post5[index].degree() == 2

# Exact quadratic leading coefficients before the H5 split.
assert sp.factor(post5[6].coeff_monomial(C2**2) + 128 * h**10 * m**2 * q**6) == 0
H7 = (
    -2 * C1 * h**4 * q**2
    - 3 * b * h * m * q
    + 2 * h**7 * q**3
    - 3 * h * m**2
    + 9 * m**2 * q
)
assert sp.factor(
    post5[7].coeff_monomial(C2**2) - 768 * h**10 * m * q**6 * H7
) == 0

# H5 != 0: clear the legal C2 pivot without simplifying a huge rational
# substitution. E_n=K5^2*M_n(-R5_0/K5) is polynomial exactly.
generic_residuals = {}
for index, expected_content, expected_total, expected_terms, expected_degrees in (
    (6, 256, 47, 350, (5, 6, 6, 30, 14, 11)),
    (7, 384, 53, 586, (5, 7, 6, 34, 16, 12)),
):
    P = post5[index]
    degree = P.degree()
    cleared = sp.expand(
        sum(
            coefficient
            * (-R5_0) ** monomial[0]
            * K5 ** (degree - monomial[0])
            for monomial, coefficient in P.terms()
        )
    )
    polynomial = sp.Poly(cleared, *variables, domain=sp.QQ)
    content, primitive = polynomial.primitive()
    assert content == expected_content
    assert primitive.total_degree() == expected_total + 17
    assert len(primitive.terms()) == expected_terms
    residual = sp.Poly(
        sp.cancel(primitive.as_expr() / (h**10 * q**6 * m)),
        *variables,
        domain=sp.QQ,
    )
    assert residual.total_degree() == expected_total
    assert len(residual.terms()) == expected_terms
    assert tuple(residual.degree(variable) for variable in variables) == expected_degrees
    assert residual.content() == 1
    generic_residuals[index] = residual

assert sp.gcd(generic_residuals[6], generic_residuals[7]).total_degree() == 0

# Shared-band allocation (ord_a B,ord_c B)=(1,1): m=b*h. The residual
# monomial b*h^11 is legal there; remove it before the gcd audit.
shared = {}
for index, expected_total, expected_terms, expected_degrees in (
    (6, 36, 168, (5, 10, 6, 22, 14)),
    (7, 41, 232, (5, 11, 6, 24, 16)),
):
    shared_expr = sp.expand(generic_residuals[index].as_expr().subs(m, b * h))
    shared[index] = sp.Poly(
        sp.cancel(shared_expr / (b * h**11)),
        C1,
        b,
        c,
        h,
        q,
        domain=sp.QQ,
    )
    assert shared[index].total_degree() == expected_total
    assert len(shared[index].terms()) == expected_terms
    assert tuple(shared[index].degree(variable) for variable in (C1, b, c, h, q)) == expected_degrees
    assert shared[index].content() == 1
assert sp.gcd(shared[6], shared[7]).total_degree() == 0

# H5=0: solve C1 using only h*q and verify the exact first exceptional
# residual J5 and the genuinely quadratic g6 equation.
C1_h5 = sp.factor(
    (-4 * b * h * m * q + 4 * h**7 * q**3 - 3 * h * m**2 + 9 * m**2 * q)
    / (4 * h**4 * q**2)
)
assert sp.factor(H5.subs(C1, C1_h5)) == 0
J5 = (
    8 * b * h**15 * q**5
    + 32 * c**3 * h**12 * m * q**4
    - 48 * c**2 * h**13 * m * q**4
    + 16 * c**2 * h**12 * m * q**5
    + 8 * c**2 * h**6 * m**3 * q**2
    - 24 * c * h**7 * m**3 * q**2
    + 8 * c * h**6 * m**3 * q**3
    + 4 * h**15 * m * q**4
    - 12 * h**14 * m * q**5
    - 3 * h * m**5
    + m**5 * q
)
assert sp.factor(R5_0.subs(C1, C1_h5) - 4 * q**2 * J5) == 0

g6_h5 = sp.cancel(
    g[6].subs({C0: C0_forced, d0: d0_forced, C1: C1_h5})
)
M6_h5, den6_h5 = g6_h5.as_numer_denom()
assert sp.factor(den6_h5 - 32 * h**19 * q**7) == 0
P6_h5 = sp.Poly(
    sp.expand(M6_h5), C2, domain=sp.QQ.frac_field(b, c, h, q, m)
)
assert P6_h5.degree() == 2
assert sp.factor(P6_h5.coeff_monomial(C2**2) + 16 * h**10 * m**2 * q**4) == 0
L1 = h**14 * q**5 - 3 * h**8 * m**2 * q**2 + 9 * h**7 * m**2 * q**3 - 3 * h * m**4 + 3 * m**4 * q
assert sp.factor(P6_h5.coeff_monomial(C2) - 16 * h**5 * q**2 * L1) == 0

print("PASS R29 [3,2,1] simple-zero g6/g7 later-contact filter")
print("H5!=0: Q6/Q7 fingerprints", (47, 350), (53, 586), "and gcd=1")
print("shared m=b*h: residual fingerprints", (36, 168), (41, 232), "and gcd=1")
print("H5=0: R5_0=4*q^2*J5; g6 has nonzero quadratic C2 coefficient")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g7")
