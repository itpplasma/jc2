#!/usr/bin/env python3
"""Exact bounded controls for the q=3 source/mate adapter gap.

This replay keeps three claims separate:

* a P-only retained-prefix control has an exact affine critical point;
* an actual native-shaped polynomial pair has the advertised terminal shadow;
* both exact Jacobian defects are nonzero, so neither control is a Keller
  source.

It is not a source-to-chart proof, a Keller certificate, or a JC2 result.
"""
from __future__ import annotations

import sympy as sp


x, y, T, Z, u, W, c = sp.symbols("x y T Z u W c")


def support_within(poly: sp.Expr, xmax: int, ymax: int) -> None:
    terms = sp.Poly(sp.expand(poly), x, y).terms()
    assert terms
    assert all(0 <= i <= xmax and 0 <= j <= ymax
               for (i, j), _ in terms)


def reduce_c_relation(expr: sp.Expr) -> sp.Expr:
    """Reduce an expression modulo 15*c**3-1 over Q(x,y)."""
    modulus = sp.Poly(15*c**3 - 1, c, domain=sp.EX)
    polynomial = sp.Poly(sp.expand(expr), c, domain=sp.EX)
    return sp.factor(sp.rem(polynomial, modulus).as_expr())


def prefix_control() -> dict[str, object]:
    H = y**2 * (x**2*y - 1)
    K = sp.expand(H + y + x*y)
    P = sp.expand(K**2 + K + x)
    Ppoly = sp.Poly(P, x, y)

    support_within(P, 4, 6)
    assert Ppoly.degree(x) == 4
    assert Ppoly.degree(y) == 6
    assert Ppoly.coeff_monomial(x**4*y**6) == 1
    assert len(Ppoly.terms()) == 13

    chart = sp.cancel(K.subs(
        {x: T*Z, y: T**-2/Z}, simultaneous=True
    ) * T**4)
    expected_chart = (Z - 1)/Z**2 + T**2/Z + T**3
    assert sp.cancel(chart - expected_chart) == 0

    E = u/(1 + u)**2 + T**2/(1 + u) + T**3
    u0 = -T**2 - T**3
    residual = sp.factor(sp.together(E.subs(u, u0)))
    expected_residual = (
        T**4*(T + 1)*(T**4 + T**3 - 2*T - 1)
        /(T**3 + T**2 - 1)**2
    )
    assert sp.factor(residual - expected_residual) == 0
    numerator, denominator = sp.fraction(sp.cancel(residual))
    assert sp.Poly(numerator, T).as_dict()
    assert min(monomial[0] for monomial, _ in
               sp.Poly(numerator, T).terms()) == 4
    assert min(monomial[0] for monomial, _ in
               sp.Poly(denominator, T).terms()) == 0

    Px, Py = sp.diff(P, x), sp.diff(P, y)
    basis = sp.groebner([Px, Py], x, y, order="lex")
    L = sp.expand(
        13190086*x - 20717856*y**8 + 106378992*y**7
        - 126966096*y**6 + 1835028*y**5 - 23227476*y**4
        + 76705800*y**3 + 19220520*y**2 - 11699057*y
        + 15870997
    )
    R = sp.expand(
        32*y**9 - 144*y**8 + 96*y**7 + 108*y**6 + 24*y**5
        - 72*y**4 - 72*y**3 - 9*y**2 - 32*y - 23
    )
    assert {sp.expand(poly.as_expr()) for poly in basis.polys} == {L, R}
    assert basis.is_zero_dimensional
    assert basis.reduce(sp.Integer(1))[1] != 0
    assert sp.degree(R, y) == 9

    return {
        "rectangle": (4, 6),
        "prefix": "1-T^2-T^3+O(T^4)",
        "groebner_basis_degrees": (sp.degree(L, x) + sp.degree(L, y),
                                   sp.degree(R, y)),
        "proper_zero_dimensional_critical_ideal": True,
        "keller_mate_possible": False,
    }


def native_pair_control() -> dict[str, object]:
    z = x**2*y
    H = y**2 * (z - 1)
    P = sp.expand(H**2 + 2*c*x)
    Q = sp.expand(
        H**5 + H**4 + c*x*(5*H**3 + 4*H**2)
        + c**2*x**2*(4 + sp.Rational(15, 2)*H)
    )
    support_within(P, 4, 6)
    support_within(Q, 10, 15)
    assert sp.Poly(P, x, y).coeff_monomial(x**4*y**6) == 1
    assert sp.Poly(Q, x, y).coeff_monomial(x**10*y**15) == 1

    endpoint = {x: T*(1 + T**4*W),
                y: T**-2/(1 + T**4*W)}
    Pseries = sp.series(
        sp.cancel(P.subs(endpoint, simultaneous=True)), T, 0, 7
    ).removeO().expand()
    Qseries = sp.series(
        sp.cancel(Q.subs(endpoint, simultaneous=True)), T, 0, 7
    ).removeO().expand()
    expected_P = (
        W**2 + 2*c*T - 4*W**3*T**4 + 2*c*W*T**5
    )
    expected_Q = (
        W**5 + W**4 + c*(5*W**3 + 4*W**2)*T
        + c**2*(4 + sp.Rational(15, 2)*W)*T**2
        - (10*W**6 + 8*W**5)*T**4
        - c*(25*W**4 + 12*W**3)*T**5
        + 8*c**2*W*T**6
    )
    assert sp.expand(Pseries - expected_P) == 0
    assert sp.expand(Qseries - expected_Q) == 0

    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y)
                  - sp.diff(P, y)*sp.diff(Q, x))
    assert sp.factor(J - 15*c**3*z*(3*z - 2)) == 0
    reduced_J = reduce_c_relation(J)
    assert sp.factor(reduced_J - z*(3*z - 2)) == 0
    assert sp.expand(reduced_J - 1 - (z - 1)*(3*z + 1)) == 0

    Qplus = sp.expand(Q + sp.Rational(2, 7)*x**7)
    support_within(Qplus, 10, 15)
    Jplus = sp.expand(sp.diff(P, x)*sp.diff(Qplus, y)
                      - sp.diff(P, y)*sp.diff(Qplus, x))
    reduced_plus_defect = reduce_c_relation(Jplus - 1)
    expected_plus_defect = -(
        z - 1
    )**2*(12*z**3 + 4*z**2 + 4*z + 1)
    assert sp.factor(reduced_plus_defect - expected_plus_defect) == 0
    assert expected_plus_defect != 0

    return {
        "rectangles": ((4, 6), (10, 15)),
        "leakage": "h_1=c at g=W",
        "jacobian_defect": "(z-1)(3z+1)",
        "corrected_first_terminal_mismatch": "T^10",
        "keller": False,
    }


def main() -> int:
    prefix = prefix_control()
    native = native_pair_control()
    print("PASS bounded q=3 source/mate adapter controls")
    print("P-only prefix/critical-point control:", prefix)
    print("native polynomial shadow control:", native)
    print("source-faithful q=3 Keller adapter: OPEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
