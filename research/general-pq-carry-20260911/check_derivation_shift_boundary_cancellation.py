"""Exact replay for the derivation-shift pole-cancellation control."""

from __future__ import annotations

import sympy as sp


def check_automorphism(n: int, k: int, m: int) -> None:
    x, y, u, xi = sp.symbols("x y u xi")
    P = x + y**n
    Q = y + P**k
    jac = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    assert sp.expand(jac) == 1

    # The displayed inverse in (P,Q) coordinates is exact.
    y_inv = Q - P**k
    x_inv = P - y_inv**n
    assert sp.expand(y_inv - y) == 0
    assert sp.expand(x_inv - x) == 0

    y_u = xi - u ** (-m) - u**k
    x_u = u - y_u**n
    P_u = sp.factor(P.subs({x: x_u, y: y_u}))
    Q_u = sp.factor(Q.subs({x: x_u, y: y_u}))
    assert P_u == u
    assert sp.simplify(Q_u - (xi - u ** (-m))) == 0

    # In (u,xi), dP^dQ=du^dxi, so the determinant-one contact form is exact.
    assert sp.expand(
        sp.diff(u, u) * sp.diff(xi - u ** (-m), xi)
        - sp.diff(u, xi) * sp.diff(xi - u ** (-m), u)
    ) == 1


def check_canonical_rows(n: int, beta: int, max_ell: int = 4) -> None:
    assert n % beta == 0
    p = n // beta
    x, y = sp.symbols("x y")
    q = x * y ** (-n)
    # The root expansion is checked directly in the local variable q.
    root = sp.series((1 + q) ** sp.Rational(1, n), q, 0, max_ell + 1).removeO()
    for ell in range(1, max_ell + 1):
        coeff = sp.expand(root).coeff(q, ell)
        assert coeff == sp.binomial(sp.Rational(1, n), ell)
        # y*q^ell = x^ell*y^(1-n*ell) = x^ell*y*D^(-p*ell).
        assert sp.simplify(y * q**ell - x**ell * y ** (1 - n * ell)) == 0
    assert p >= 1


def main() -> None:
    for n in (2, 3, 4, 5):
        for k in (1, 2):
            for m in (1, 2):
                check_automorphism(n, k, m)
    for n, beta in ((4, 2), (6, 2), (6, 3), (8, 2)):
        check_canonical_rows(n, beta)
    print("derivation-shift boundary cancellation: exact replay passed")
    print("bounded (P,Q+S) can coexist with a pole of actual Q")
    print("scope: automorphism control; residual two-ended Magnus attachment remains open")


if __name__ == "__main__":
    main()
