#!/usr/bin/env python3
"""Exact H5=0 g11 filter for the [3,2,1] simple-zero chart.

The checker rebuilds the literal packet-13 source, retains H5=0 and J5=0,
and compares the new P11 contact with the legal quadratic P6 pivot.  It
reports a necessary quadratic-remainder norm only; it makes no local-cap or
partition-closure claim.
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

# Keep actual root positions a=c-h, c, d=c+q.  The [3,2,1] chart requires
# h*q*(h+q)*m != 0; neither h+q nor the leakage scalar is inverted below.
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


g = h5_branch(11)
assert g[1] == 0
assert g[2] == 0
assert g[3] == 0
assert g[4] == 0

# Retain the order-five equation J5=0.  It is independent of C2 on H5=0.
J5_expr = (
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
J5 = sp.Poly(J5_expr, b, c, h, q, m, domain=sp.QQ)
num5, den5 = sp.together(g[5]).as_numer_denom()
assert sp.factor(den5 - 32 * h**15 * q**5) == 0
P5 = sp.Poly(
    sp.expand(num5), C2, domain=sp.QQ.frac_field(b, c, h, q, m)
)
assert P5.degree() == 0
assert sp.factor(P5.as_expr() - J5_expr) == 0


def contact_polynomial(index: int, denominator_expected, degree_expected):
    numerator, denominator = sp.cancel(g[index]).as_numer_denom()
    assert sp.factor(denominator - denominator_expected) == 0
    polynomial = sp.Poly(
        sp.expand(numerator), C2, domain=sp.QQ.frac_field(b, c, h, q, m)
    )
    assert polynomial.degree() == degree_expected
    return polynomial


P6 = contact_polynomial(6, 32 * h**19 * q**7, 2)
P10 = contact_polynomial(10, 2048 * h**35 * q**15, 4)
P11 = contact_polynomial(11, 8192 * h**39 * q**17, 4)
assert sp.factor(P6.coeff_monomial(C2**2) + 16 * h**10 * m**2 * q**4) == 0
assert sp.factor(
    P10.coeff_monomial(C2**4) + 3072 * h**20 * m**2 * q**10
) == 0
assert sp.factor(
    P11.coeff_monomial(C2**4)
    + 43008 * h**20 * m**2 * q**10
    * (b * h * q + 2 * h * m - 6 * m * q)
) == 0

# Divide P11 by the legal quadratic P6 over Q(b,c,h,q,m).  A common C2 root
# forces the quadratic norm of the resulting linear remainder to vanish.
variables = (b, c, h, q, m)
field = sp.QQ.frac_field(*variables)
quotient, remainder = sp.div(P11, P6, domain=field)
assert remainder.degree() == 1
r1 = sp.cancel(remainder.coeff_monomial(C2))
r0 = sp.cancel(remainder.coeff_monomial(1))
a6 = sp.factor(P6.coeff_monomial(C2**2))
b6 = sp.factor(P6.coeff_monomial(C2))
c6 = sp.factor(P6.coeff_monomial(1))
norm = sp.together(a6 * r0**2 - b6 * r0 * r1 + c6 * r1**2)
norm_numerator, norm_denominator = norm.as_numer_denom()
assert sp.factor(norm_denominator - m**8) == 0

raw = sp.Poly(sp.expand(norm_numerator), *variables, domain=sp.QQ)
content, primitive = raw.primitive()
assert content == 784
terms = primitive.terms()
minimum_exponents = tuple(
    min(monomial[j] for monomial, _ in terms) for j in range(5)
)
assert minimum_exponents == (0, 0, 10, 6, 4)
legal_factor = h**10 * q**6 * m**4
S611 = sp.Poly(
    sp.cancel(primitive.as_expr() / legal_factor),
    *variables,
    domain=sp.QQ,
)
assert (S611.total_degree(), len(S611.terms())) == (133, 6424)
assert tuple(S611.degree(v) for v in variables) == (10, 16, 94, 38, 28)
assert S611.content() == 1
assert sp.gcd(S611, J5).total_degree() == 0

# The shared allocation m=b*h is a legal specialization.  Keep its factor
# explicit and do not identify it with the complementary m!=b*h chart.
shared_raw = sp.Poly(
    sp.expand(S611.as_expr().subs(m, b * h)), b, c, h, q, domain=sp.QQ
)
shared_terms = shared_raw.terms()
shared_minimum_exponents = tuple(
    min(monomial[j] for monomial, _ in shared_terms) for j in range(4)
)
assert shared_minimum_exponents == (2, 0, 28, 0)
S611_shared = sp.Poly(
    sp.cancel(shared_raw.as_expr() / (b**2 * h**28)),
    b, c, h, q,
    domain=sp.QQ,
)
J5_shared = sp.Poly(
    sp.cancel(J5_expr.subs(m, b * h) / (b * h**5)),
    b, c, h, q,
    domain=sp.QQ,
)
assert sp.gcd(S611_shared, J5_shared).total_degree() == 0

print("PASS R29 [3,2,1] simple-zero H5=0 g11 filter")
print("P6/P10/P11 C2 degrees", P6.degree(), P10.degree(), P11.degree())
print(
    "S611 factor exponents",
    minimum_exponents,
    "degree/terms",
    S611.total_degree(),
    len(S611.terms()),
)
print(
    "shared S611 factor exponents",
    shared_minimum_exponents,
    "degree/terms",
    S611_shared.total_degree(),
    len(S611_shared.terms()),
)
print("gcd(S611,J5)=gcd(shared S611,shared J5)=1")
print(
    "scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], H5=0, contacts through g11"
)
