#!/usr/bin/env python3
"""Bounded exact checks for the delta-one zero-J control family.

The proof in result.md is uniform in h,m. This script is only a regression
check on selected small instances; it is not evidence for the universal claim.
"""

import sympy as sp

s, t, u, z, X = sp.symbols("s t u z X")


def membership_rows(F, N):
    poly_t = sp.Poly(sp.expand(F), t)
    rows = []
    for j in range(N + 1):
        row = sp.Integer(0)
        for ell in range(j, N + 1):
            coefficient = poly_t.coeff_monomial(t**ell).subs(s, 1 / u)
            row += (
                (-1) ** (ell - j)
                * sp.binomial(ell, j)
                * u ** (2 * ell + j)
                * coefficient
            )
        row = sp.cancel(sp.expand(row))
        assert sp.denom(row) == 1, (j, row)
        assert sp.Poly(row, u), (j, row)
        rows.append(row)
    return rows


def check(h, m):
    k = m * h + 1
    assert sp.gcd(h, k) == 1
    L = h * k - h - k
    Qx = sp.expand(sum(sp.binomial(sp.Rational(k, h), i) * X ** (k - h * i)
                       for i in range(m + 1)))
    Wx = sp.expand(Qx**h - (X**h + 1) ** k)
    omitted = sp.binomial(sp.Rational(k, h), m + 1)
    assert sp.degree(Wx, X) == L + 1
    assert sp.LC(sp.Poly(Wx, X)) == -h * omitted

    xst = s**3 * t**2
    P = xst**h + 1
    Q = sp.expand(sum(sp.binomial(sp.Rational(k, h), i) * xst ** (k - h * i)
                      for i in range(m + 1)))
    W = sp.expand(Q**h - P**k)
    w = 2 * (L + 1)
    D = 2 * (h + k) - 2
    assert sp.degree(W, t) == w
    assert 2 * h * k - w == D
    assert w - (2 * L + 1) == 1

    A = sp.expand(z ** (2 * h) * P.subs(t, 1 / z))
    B = sp.expand(z ** (2 * k) * Q.subs(t, 1 / z))
    G = sp.expand(z**w * W.subs(t, 1 / z))
    assert sp.expand(B**h - A**k - z**D * G) == 0

    assert len(membership_rows(P, 2 * h)) == 2 * h + 1
    assert len(membership_rows(Q, 2 * k)) == 2 * k + 1
    assert sp.expand(sp.diff(P, s) * sp.diff(Q, t)
                      - sp.diff(P, t) * sp.diff(Q, s)) == 0
    return h, m, k, w, D


if __name__ == "__main__":
    samples = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]
    for sample in samples:
        print("PASS", check(*sample))
