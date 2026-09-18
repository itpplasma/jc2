#!/usr/bin/env python3
"""Exact g8/generic and H5=0 filters for the [3,2,1] simple-zero chart.

This checker extends the literal packet-13 reconstruction through g8.  It
does not claim that any remaining common zero set is empty.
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

# The packet-13 reconstruction retains absolute c.  The remaining simple
# root contributes no local intersection on the partition locus.
d = D["d"]
assert sp.factor(sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2) == 0
assert sp.expand(A_global.subs(u, d)) == 0


def fast_branch(B_local: sp.Expr, D_local: sp.Expr, order: int):
    """Compute the smooth Hensel branch without expensive per-coefficient factor."""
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


g = fast_branch(m * t + b * t**2, d0 - b * (c + t), 8)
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

# Numerators after the d0 pivot, as polynomials in C2.
forced_g5 = sp.together(g[5].subs(d0, d0_forced))
M5, den5 = forced_g5.as_numer_denom()
P5 = sp.Poly(
    sp.expand(M5), C2, domain=sp.QQ.frac_field(C1, b, c, h, q, m)
)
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
for index, expected_den in (
    (6, 256 * h**19 * q**9),
    (7, 1024 * h**23 * q**11),
    (8, 4096 * h**27 * q**13),
):
    numerator, denominator = sp.together(g[index].subs(d0, d0_forced)).as_numer_denom()
    assert sp.factor(denominator - expected_den) == 0
    post5[index] = sp.Poly(
        sp.expand(numerator),
        C2,
        domain=sp.QQ.frac_field(C1, b, c, h, q, m),
    )

assert post5[6].degree() == 2
assert post5[7].degree() == 2
assert post5[8].degree() == 3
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

# H5!=0: clear C2=-R5_0/K5 exactly. The C2 degree is 2 for Q6,Q7 and 3
# for Q8, so the corresponding powers of K5 clear all denominators.
generic = {}
for index, expected_content, expected_factor, expected_total, expected_terms, expected_degrees in (
    (6, 256, h**10 * q**6 * m, 47, 350, (5, 6, 6, 30, 14, 11)),
    (7, 384, h**10 * q**6 * m, 53, 586, (5, 7, 6, 34, 16, 12)),
    (8, 4096, h**15 * q**9 * m, 70, 1694, (7, 9, 9, 45, 21, 16)),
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
    residual = sp.Poly(
        sp.cancel(primitive.as_expr() / expected_factor),
        *variables,
        domain=sp.QQ,
    )
    assert residual.total_degree() == expected_total
    assert len(residual.terms()) == expected_terms
    assert tuple(residual.degree(variable) for variable in variables) == expected_degrees
    assert residual.content() == 1
    generic[index] = residual

# The prior Q6/Q7 gcd remains one; Q8 is an additional exact equation.
assert sp.gcd(generic[6], generic[7]).total_degree() == 0

# Shared allocation m=b*h.  Remove only the legal monomials found in the
# exact primitive residuals.
shared6 = sp.Poly(
    sp.cancel(generic[6].as_expr().subs(m, b * h) / (b * h**11)),
    C1, b, c, h, q, domain=sp.QQ
)
shared7 = sp.Poly(
    sp.cancel(generic[7].as_expr().subs(m, b * h) / (b * h**11)),
    C1, b, c, h, q, domain=sp.QQ
)
shared8 = sp.Poly(
    sp.cancel(generic[8].as_expr().subs(m, b * h) / (b**2 * h**16)),
    C1, b, c, h, q, domain=sp.QQ
)
assert (shared6.total_degree(), len(shared6.terms())) == (36, 168)
assert (shared7.total_degree(), len(shared7.terms())) == (41, 232)
assert (shared8.total_degree(), len(shared8.terms())) == (53, 589)
assert tuple(shared8.degree(v) for v in (C1, b, c, h, q)) == (7, 14, 9, 33, 21)
assert sp.gcd(shared6, shared7).total_degree() == 0

# H5=0 branch, retaining J5 instead of dividing by it.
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

exceptional = {}
for index, expected_den, expected_degree in (
    (6, 32 * h**19 * q**7, 2),
    (7, 64 * h**23 * q**9, 2),
    (8, 256 * h**27 * q**11, 3),
):
    numerator, denominator = sp.cancel(
        g[index].subs({C0: C0_forced, d0: d0_forced, C1: C1_h5})
    ).as_numer_denom()
    assert sp.factor(denominator - expected_den) == 0
    exceptional[index] = sp.Poly(
        sp.expand(numerator), C2,
        domain=sp.QQ.frac_field(b, c, h, q, m)
    )
    assert exceptional[index].degree() == expected_degree

assert sp.factor(
    exceptional[6].coeff_monomial(C2**2) + 16 * h**10 * m**2 * q**4
) == 0
assert sp.factor(
    exceptional[7].coeff_monomial(C2**2)
    + 24 * h**10 * m**2 * q**4 * (2 * b * h * q + 3 * h * m - 9 * m * q)
) == 0
assert sp.factor(
    exceptional[8].coeff_monomial(C2**3) + 256 * h**15 * m**2 * q**7
) == 0

R67 = sp.resultant(exceptional[6], exceptional[7], C2)
R67_residual = sp.Poly(
    sp.cancel(R67 / (576 * h**21 * m**3 * q**10)),
    b, c, h, q, m,
    domain=sp.QQ,
)
assert (R67_residual.total_degree(), len(R67_residual.terms())) == (68, 284)
assert tuple(R67_residual.degree(v) for v in (b, c, h, q, m)) == (2, 9, 49, 18, 15)
assert R67_residual.content() == 1
assert sp.gcd(
    R67_residual,
    sp.Poly(J5, b, c, h, q, m, domain=sp.QQ),
).total_degree() == 0

J5_shared = sp.Poly(
    sp.cancel(J5.subs(m, b * h) / (b * h**5)),
    b, c, h, q,
    domain=sp.QQ,
)
R67_shared = sp.Poly(
    sp.cancel(R67_residual.as_expr().subs(m, b * h) / (b * h**15)),
    b, c, h, q,
    domain=sp.QQ,
)
assert (R67_shared.total_degree(), len(R67_shared.terms())) == (52, 164)
assert tuple(R67_shared.degree(v) for v in (b, c, h, q)) == (14, 9, 35, 18)
assert R67_shared.content() == 1
assert sp.gcd(R67_shared, J5_shared).total_degree() == 0

print("PASS R29 [3,2,1] simple-zero g8 and H5=0 next filter")
print("H5!=0: Q8 degree/terms", generic[8].total_degree(), len(generic[8].terms()))
print("shared m=b*h: Q8 residual", shared8.total_degree(), len(shared8.terms()))
print("H5=0: P6/P7/P8 degrees", exceptional[6].degree(), exceptional[7].degree(), exceptional[8].degree())
print("Res_C2(P6,P7) residual degree/terms", R67_residual.total_degree(), len(R67_residual.terms()))
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g8")
