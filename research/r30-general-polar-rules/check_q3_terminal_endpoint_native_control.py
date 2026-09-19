#!/usr/bin/env python3
"""Exact q=3 terminal-endpoint identities and a native non-Keller control.

This is a bounded source-bridge discovery control.  It uses the terminal
Newton endpoint in the (delta,r,s)=(4,2,3) cell, not the total-degree top row.
It does not construct a Keller pair or prove passport-to-chart applicability.
"""
from __future__ import annotations

import sympy as sp


t, W = sp.symbols("t W")
beta, b, c = sp.symbols("beta b c", nonzero=True)
x, y, Z = sp.symbols("x y Z")


def support(poly, xmax, ymax):
    return all(0 <= i <= xmax and 0 <= j <= ymax
               for (i, j), _ in sp.Poly(sp.expand(poly), x, y).terms())


def check_chart_determinant():
    z = 1 + t**4 * W
    xx = t * z
    yy = t**-2 / z
    det = sp.det(sp.Matrix([
        [sp.diff(xx, t), sp.diff(xx, W)],
        [sp.diff(yy, t), sp.diff(yy, W)],
    ]))
    assert sp.cancel(det - t**2 / z) == 0


def check_quadratic_cubic_endpoint():
    """The delta=4 endpoint forces b != 0 in the nodal normal form."""
    a = c * t**3 / (3 * b)
    P = W**2 + a
    Q = beta * W**3 + b * W + sp.Rational(3, 2) * beta * a * W
    J = sp.expand(sp.diff(P, t) * sp.diff(Q, W)
                  - sp.diff(P, W) * sp.diff(Q, t))
    assert sp.series(J, t, 0, 4).removeO().expand() == c * t**2

    # If b=0 and a starts at order k, the first self-interaction is odd.
    for k in range(1, 7):
        ak = sp.symbols(f"a{k}", nonzero=True)
        ak_series = ak * t**k
        Pc = W**2 + ak_series
        Qc = beta * W**3 + sp.Rational(3, 2) * beta * ak_series * W
        Jc = sp.factor(
            sp.diff(Pc, t) * sp.diff(Qc, W)
            - sp.diff(Pc, W) * sp.diff(Qc, t)
        )
        assert sp.expand(Jc - sp.Rational(3, 2) * beta * k * ak**2
                         * t**(2 * k - 1)) == 0
        assert 2 * k - 1 != 2


def check_native_control():
    """Literal q=3 support/corners and endpoint jet, but J is not constant."""
    H = y**2 * (x**2 * y - 1)
    z = x**2 * y
    P = sp.expand(H**2 + x**3 / 3)
    Q = sp.expand(H**3 + H + x**3 * H / 2)
    assert support(P, 4, 6)
    assert support(Q, 6, 9)
    assert sp.Poly(P, x, y).coeff_monomial(x**4 * y**6) == 1
    assert sp.Poly(Q, x, y).coeff_monomial(x**6 * y**9) == 1

    Jxy = sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                    - sp.diff(P, y) * sp.diff(Q, x))
    expected = z * (3 * z - 2) * (1 + x**3 / 2)
    assert sp.expand(Jxy - expected) == 0
    assert Jxy != 1

    # An affine critical point is an independent no-mate certificate.
    assert sp.diff(P, x).subs({x: 0, y: 0}) == 0
    assert sp.diff(P, y).subs({x: 0, y: 0}) == 0

    zz = 1 + t**4 * W
    Pt = P.subs({x: t * zz, y: t**-2 / zz}, simultaneous=True)
    Qt = Q.subs({x: t * zz, y: t**-2 / zz}, simultaneous=True)
    assert sp.limit(Pt, t, 0) == W**2
    assert sp.limit(Qt, t, 0) == W**3 + W

    Jtw = sp.expand(sp.diff(Pt, t) * sp.diff(Qt, W)
                    - sp.diff(Pt, W) * sp.diff(Qt, t))
    assert sp.limit(Jtw / t**2, t, 0) == 1
    assert sp.series(Jtw, t, 0, 3).removeO().expand() == t**2


def main() -> int:
    check_chart_determinant()
    print("PASS (delta,r,s)=(4,2,3) terminal chart determinant")
    check_quadratic_cubic_endpoint()
    print("PASS inhomogeneous endpoint forces nodal b != 0")
    check_native_control()
    print("PASS native support/corners and endpoint jet for non-Keller control")
    print("scope: terminal endpoint implication plus source-shaped control; no bridge")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
