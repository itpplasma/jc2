#!/usr/bin/env python3
"""Exact H5=0 g10 filter for the [3,2,1] simple-zero chart.

The checker rebuilds the literal packet source, solves H5=0 for C1, and
uses a quadratic-remainder norm for the common P6/P10 C2 root.  It makes no
local-cap or partition-closure claim.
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
A_global, C, E = D["A_global"], D["C"], D["E"]
coefficient_lists = D["coefficient_lists"]
total_coefficient = D["total_coefficient"]

# Retain actual root positions.  The nominal [3,2,1] partition requires
# h*q*(h+q) != 0; no translation or separation normalization is used.
d = D["d"]
assert sp.factor(
    sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2
) == 0
assert sp.expand(A_global.subs(u, d)) == 0

C0_forced = -m**2 / (4 * h**3 * q)
C1_h5 = sp.factor(
    (-4 * b * h * m * q + 4 * h**7 * q**3 - 3 * h * m**2 + 9 * m**2 * q)
    / (4 * h**4 * q**2)
)
d0_h5 = sp.factor(
    (
        -C1 * m / (2 * h**3 * q)
        + b * c
        - b * m**2 / (4 * h**6 * q**2)
        - m**3 / (8 * h**6 * q**3)
        + 3 * m**3 / (8 * h**7 * q**2)
    ).subs(C1, C1_h5)
)


def h5_branch(order: int):
    """Compute literal Hensel polar coefficients after the H5=0 pivot."""
    substitutions = {C0: C0_forced, C1: C1_h5}
    psi = sp.expand(
        A_global.subs(u, c + t)
        + s * (m * t + b * t**2)
        + s**2 * C.subs(substitutions)
        + s**3 * (d0_h5 - b * (c + t))
        + s**4 * E.subs(substitutions)
    )
    F = sp.diff(psi, t)
    G = sp.expand(4 * psi - s * sp.diff(psi, s))
    f_coeffs = coefficient_lists(F)
    g_coeffs = coefficient_lists(G)
    f_t = sp.factor(f_coeffs[0].coeff_monomial(t))
    assert sp.factor(f_t + 2 * h**3 * q) == 0

    branch = [sp.S.Zero]
    for n in range(1, order + 1):
        branch.append(
            sp.cancel(-total_coefficient(f_coeffs, branch, n) / f_t)
        )
    return {
        n: sp.cancel(total_coefficient(g_coeffs, branch, n))
        for n in range(1, order + 1)
    }


g = h5_branch(10)
assert g[1] == 0
assert g[2] == 0
assert g[3] == 0
assert g[4] == 0

# P5 is independent of C2 on H5=0.  Retain it as the exact J5 equation.
P = {}
for index, expected_den, expected_degree in (
    (5, 32 * h**15 * q**5, 0),
    (6, 32 * h**19 * q**7, 2),
    (9, 2048 * h**31 * q**13, 3),
    (10, 2048 * h**35 * q**15, 4),
):
    numerator, denominator = sp.together(g[index]).as_numer_denom()
    assert sp.factor(denominator - expected_den) == 0
    P[index] = sp.Poly(
        sp.expand(numerator), C2,
        domain=sp.QQ.frac_field(b, c, h, q, m),
    )
    assert P[index].degree() == expected_degree

J5 = sp.Poly(P[5].as_expr(), b, c, h, q, m, domain=sp.QQ)
assert J5.total_degree() == 21
assert sp.factor(
    P[6].coeff_monomial(C2**2) + 16 * h**10 * m**2 * q**4
) == 0
assert sp.factor(
    P[9].coeff_monomial(C2**3)
    + 1280 * h**15 * m**2 * q**7
    * (4 * b * h * q + 7 * h * m - 21 * m * q)
) == 0
assert sp.factor(
    P[10].coeff_monomial(C2**4) + 3072 * h**20 * m**2 * q**10
) == 0

# P6 is quadratic with a legal nonzero leading coefficient.  Divide P10 by
# P6 over the rational function field.  The linear remainder has the same
# common C2 roots, and its quadratic norm is the exact necessary filter
# a*r0^2-b6*r0*r1+c6*r1^2.
variables = (b, c, h, q, m)
field = sp.QQ.frac_field(*variables)
quotient, remainder = sp.div(P[10], P[6], domain=field)
assert remainder.degree() == 1
r1 = sp.cancel(remainder.coeff_monomial(C2))
r0 = sp.cancel(remainder.coeff_monomial(1))
a6 = sp.factor(P[6].coeff_monomial(C2**2))
b6 = sp.factor(P[6].coeff_monomial(C2))
c6 = sp.factor(P[6].coeff_monomial(1))
norm = sp.together(a6 * r0**2 - b6 * r0 * r1 + c6 * r1**2)
norm_numerator, norm_denominator = norm.as_numer_denom()
assert sp.factor(norm_denominator - m**8) == 0

raw = sp.Poly(sp.expand(norm_numerator), *variables, domain=sp.QQ)
content, primitive = raw.primitive()
assert content == 144
terms = primitive.terms()
minimum_exponents = tuple(
    min(monomial[j] for monomial, _ in terms) for j in range(5)
)
assert minimum_exponents == (0, 0, 10, 6, 4)
legal_factor = h**10 * q**6 * m**4
S610 = sp.Poly(
    sp.cancel(primitive.as_expr() / legal_factor),
    *variables,
    domain=sp.QQ,
)
assert (S610.total_degree(), len(S610.terms())) == (127, 3903)
assert tuple(S610.degree(v) for v in variables) == (8, 15, 92, 36, 26)
assert S610.content() == 1
assert sp.gcd(S610, J5).total_degree() == 0

# The shared allocation is a legal specialization, not a translation.  Its
# J5 factor b*h^5 is legal and is removed only for this gcd fingerprint.
shared_raw = sp.Poly(
    sp.expand(S610.as_expr().subs(m, b * h)),
    b, c, h, q,
    domain=sp.QQ,
)
shared_terms = shared_raw.terms()
shared_minimum_exponents = tuple(
    min(monomial[j] for monomial, _ in shared_terms) for j in range(4)
)
assert shared_minimum_exponents == (0, 0, 26, 0)
S610_shared = sp.Poly(
    sp.cancel(shared_raw.as_expr() / h**26),
    b, c, h, q,
    domain=sp.QQ,
)
assert (S610_shared.total_degree(), len(S610_shared.terms())) == (101, 978)
assert tuple(S610_shared.degree(v) for v in (b, c, h, q)) == (26, 15, 66, 36)
assert S610_shared.content() == 1
J5_shared = sp.Poly(
    sp.cancel(J5.as_expr().subs(m, b * h) / (b * h**5)),
    b, c, h, q,
    domain=sp.QQ,
)
assert sp.gcd(S610_shared, J5_shared).total_degree() == 0

print("PASS R29 [3,2,1] simple-zero H5=0 g10 remainder filter")
print("P5/P6/P9/P10 C2 degrees", P[5].degree(), P[6].degree(), P[9].degree(), P[10].degree())
print("S610 factor exponents", minimum_exponents, "degree/terms", S610.total_degree(), len(S610.terms()))
print("shared S610 factor exponents", shared_minimum_exponents, "degree/terms", S610_shared.total_degree(), len(S610_shared.terms()))
print("gcd(S610,J5)=gcd(shared S610,shared J5)=1")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], H5=0, contacts through g10")
