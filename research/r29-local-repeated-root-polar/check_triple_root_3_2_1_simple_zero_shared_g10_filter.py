#!/usr/bin/env python3
"""Independent g9/g10 filter on the shared simple-zero [3,2,1] chart.

This checker reconstructs the literal position-honest packet from the
double-root partial checker, then specializes the first-band allocation
``m=b*h``.  It does not import the generic g9 checker or assert a local cap.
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
b = D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global, C, E = D["A_global"], D["C"], D["E"]
coefficient_lists = D["coefficient_lists"]
total_coefficient = D["total_coefficient"]

# Keep the actual root positions a=c-h, c, d=c+q.  The partition
# separations h*q*(h+q) are not normalized away.
d = D["d"]
assert sp.factor(
    sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2
) == 0
assert sp.expand(A_global.subs(u, d)) == 0


def shared_branch(order: int):
    """Return the literal Hensel branch and polar coefficients through order."""
    # The shared first-band allocation is m=b*h.  Keep c in every native
    # coefficient; this is not a translation-covariant normalization.
    psi = sp.expand(
        A_global.subs(u, c + t)
        + s * (b * h * t + b * t**2)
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


g = shared_branch(10)

# The first contacts force these two exact native coefficients.  The
# following expressions retain the absolute double-root position c.
C0_forced = -b**2 / (4 * h * q)
d0_forced = sp.factor(
    -C1 * b / (2 * h**2 * q)
    + b * c
    + b**3 / (8 * h**4 * q**2)
    - b**3 / (8 * h**3 * q**3)
)
assert sp.factor(g[2].subs(C0, C0_forced)) == 0
assert sp.factor(g[3].subs(d0, d0_forced)) == 0
assert g[1] == 0
assert g[4] == 0

# On the shared allocation, canceling the common legal h^5 factor in the
# displayed g5 numerator/denominator gives the legal pivot below.  We clear
# C2 only on H5!=0.
forced_g5 = sp.together(g[5].subs({C0: C0_forced, d0: d0_forced}))
M5, den5 = forced_g5.as_numer_denom()
P5 = sp.Poly(
    sp.expand(M5), C2, domain=sp.QQ.frac_field(C1, b, c, h, q)
)
assert sp.factor(den5 - 128 * h**10 * q**7) == 0
assert P5.degree() == 1
K5 = sp.factor(P5.coeff_monomial(C2))
R5_0 = sp.factor(P5.coeff_monomial(1))
H5 = (
    -4 * C1 * h**2 * q**2
    + 4 * h**5 * q**3
    - 3 * b**2 * h
    + 5 * b**2 * q
)
assert sp.factor(K5 - 16 * b * h**3 * q**3 * H5) == 0


def residual_for(index: int, expected_den, expected_degree: int):
    numerator, denominator = sp.together(
        g[index].subs({C0: C0_forced, d0: d0_forced})
    ).as_numer_denom()
    assert sp.factor(denominator - expected_den) == 0
    P = sp.Poly(
        sp.expand(numerator), C2,
        domain=sp.QQ.frac_field(C1, b, c, h, q),
    )
    assert P.degree() == expected_degree

    # If P=sum p_i*C2^i, evaluate at C2=-R5_0/K5 and clear K5^degree.
    cleared = sp.expand(
        sum(
            coefficient
            * (-R5_0) ** monomial[0]
            * K5 ** (P.degree() - monomial[0])
            for monomial, coefficient in P.terms()
        )
    )
    variables = (C1, b, c, h, q)
    polynomial = sp.Poly(cleared, *variables, domain=sp.QQ)
    content, primitive = polynomial.primitive()
    terms = primitive.terms()
    minima = [min(monomial[j] for monomial, _ in terms) for j in range(5)]
    monomial_factor = sp.prod(
        variable**exponent
        for variable, exponent in zip(variables, minima)
    )
    residual = sp.Poly(
        sp.cancel(primitive.as_expr() / monomial_factor),
        *variables,
        domain=sp.QQ,
    )
    return content, tuple(minima), residual


content9, factor9, Q9 = residual_for(9, 32768 * h**22 * q**15, 3)
assert content9 == 20480
assert factor9 == (0, 4, 0, 9, 9)
assert (Q9.total_degree(), len(Q9.terms())) == (56, 783)
assert tuple(Q9.degree(v) for v in (C1, b, c, h, q)) == (7, 14, 9, 34, 23)
assert Q9.content() == 1

content10, factor10, Q10 = residual_for(10, 65536 * h**25 * q**17, 4)
assert content10 == 98304
assert factor10 == (0, 4, 0, 12, 12)
assert (Q10.total_degree(), len(Q10.terms())) == (70, 1542)
assert tuple(Q10.degree(v) for v in (C1, b, c, h, q)) == (9, 18, 12, 44, 28)
assert Q10.content() == 1

variables = (C1, b, c, h, q)
H5_poly = sp.Poly(H5, *variables, domain=sp.QQ)
assert sp.gcd(Q9, Q10).total_degree() == 0
assert sp.gcd(Q9, H5_poly).total_degree() == 0
assert sp.gcd(Q10, H5_poly).total_degree() == 0

print("PASS R29 [3,2,1] shared simple-zero g9/g10 independent filter")
print("Q9 residual: factor exponents", factor9, "degree/terms", Q9.total_degree(), len(Q9.terms()))
print("Q10 residual: factor exponents", factor10, "degree/terms", Q10.total_degree(), len(Q10.terms()))
print("gcd(Q9,Q10)=gcd(Q9,H5)=gcd(Q10,H5)=1")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], shared m=b*h, contacts through g10")
