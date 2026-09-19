#!/usr/bin/env python3
"""Exact generic/H5=0 g10 checkpoint for the [3,2,1] simple-zero chart.

This is a bounded fingerprint checker.  It deliberately does not attempt the
large P6/P10 resultant or claim a contact cap.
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

d = D["d"]
assert sp.factor(
    sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2
) == 0
assert sp.expand(A_global.subs(u, d)) == 0


def fast_branch(order: int):
    psi = sp.expand(
        A_global.subs(u, c + t)
        + s * (m * t + b * t**2)
        + s**2 * C
        + s**3 * (d0 - b * (c + t))
        + s**4 * E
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


g = fast_branch(10)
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
assert sp.factor(
    (m + d0_forced - 2 * b * c)
    - (m - b * c - C1 * m / (2 * h**3 * q)
       - b * m**2 / (4 * h**6 * q**2)
       - m**3 / (8 * h**6 * q**3)
       + 3 * m**3 / (8 * h**7 * q**2))
) == 0

# The allocation split is recorded without dividing by its factor:
# B(a)=h*(b*h-m), so m!=b*h is the complementary simple-zero allocation.
assert sp.factor((m * t + b * t**2).subs(t, -h) - h * (b * h - m)) == 0

forced_g5 = sp.together(g[5].subs(d0, d0_forced))
M5, den5 = forced_g5.as_numer_denom()
P5 = sp.Poly(
    sp.expand(M5), C2,
    domain=sp.QQ.frac_field(C1, b, c, h, q, m)
)
assert den5 == 128 * h**15 * q**7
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

# Generic H5!=0 Q10 residual.
num10, den10 = sp.together(g[10].subs(d0, d0_forced)).as_numer_denom()
assert sp.factor(den10 - 65536 * h**35 * q**17) == 0
P10 = sp.Poly(
    sp.expand(num10), C2,
    domain=sp.QQ.frac_field(C1, b, c, h, q, m)
)
assert P10.degree() == 4
E10 = sp.expand(
    sum(
        coefficient
        * (-R5_0) ** monomial[0]
        * K5 ** (P10.degree() - monomial[0])
        for monomial, coefficient in P10.terms()
    )
)
variables = (C1, b, c, h, q, m)
content10, primitive10 = sp.Poly(E10, *variables, domain=sp.QQ).primitive()
assert content10 == 98304
Q10 = sp.Poly(
    sp.cancel(primitive10.as_expr() / (h**20 * q**12 * m)),
    *variables,
    domain=sp.QQ,
)
assert (Q10.total_degree(), len(Q10.terms())) == (92, 5593)
assert tuple(Q10.degree(v) for v in variables) == (9, 12, 12, 60, 28, 21)
assert Q10.content() == 1

# Exceptional H5=0 branch.  Keep J5 and all later C2 pivots; do not divide
# by the displayed factors.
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

expected = {
    6: (32 * h**19 * q**7, 2, -16 * h**10 * m**2 * q**4),
    7: (64 * h**23 * q**9, 2, None),
    8: (256 * h**27 * q**11, 3, -256 * h**15 * m**2 * q**7),
    9: (2048 * h**31 * q**13, 3, None),
    10: (2048 * h**35 * q**15, 4, -3072 * h**20 * m**2 * q**10),
}
exceptional = {}
for index, (denominator_expected, degree_expected, leading_expected) in expected.items():
    numerator, denominator = sp.cancel(
        g[index].subs({C0: C0_forced, d0: d0_forced, C1: C1_h5})
    ).as_numer_denom()
    assert sp.factor(denominator - denominator_expected) == 0
    polynomial = sp.Poly(
        sp.expand(numerator), C2,
        domain=sp.QQ.frac_field(b, c, h, q, m)
    )
    assert polynomial.degree() == degree_expected
    if leading_expected is not None:
        assert sp.factor(
            polynomial.coeff_monomial(C2**degree_expected) - leading_expected
        ) == 0
    exceptional[index] = polynomial

assert sp.factor(
    exceptional[7].coeff_monomial(C2**2)
    + 24 * h**10 * m**2 * q**4
    * (2 * b * h * q + 3 * h * m - 9 * m * q)
) == 0
assert sp.factor(
    exceptional[9].coeff_monomial(C2**3)
    + 1280 * h**15 * m**2 * q**7
    * (4 * b * h * q + 7 * h * m - 21 * m * q)
) == 0

print("PASS R29 [3,2,1] generic simple-zero g10 checkpoint")
print("H5!=0: Q10 degree/terms", Q10.total_degree(), len(Q10.terms()))
print("H5=0: P6..P10 degrees", tuple(exceptional[n].degree() for n in range(6, 11)))
print("H5=0: P10 leading coefficient", sp.factor(exceptional[10].coeff_monomial(C2**4)))
print("scope: fixed packet-13 q=3, ell=0, r=2, m!=b*h chart through g10")
