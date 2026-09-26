#!/usr/bin/env python3
"""Exact representative check for the uniform two-cubic J2 construction."""

import sympy as sp


def check_case(n, a, b, alpha, beta, gamma, lam, kappa, c):
    s = sp.symbols("s")
    R = (s - a) ** 3 * (s - b) ** 3
    m = sp.Rational(a + b, 2)
    delta = b - a
    p, q, w = 4 * n, 10 * n, 6 * n + 2
    assert sp.expand(beta**2 - lam * alpha**5) == 0
    eta = sp.Rational(-kappa * beta, 2 * n * alpha * gamma)
    assert eta != 0
    M = (3 * n - 3 + 1) // 2
    L = 12 * n - 2 - 2 * M
    assert L >= 0
    assert c not in (a, b, m)

    A1 = p * alpha * (s - a) ** M * (s - b) ** M * (s - c) ** L
    assert sp.degree(A1, s) == 12 * n - 2
    assert sp.LC(sp.Poly(A1, s)) == p * alpha
    for root in (a, b):
        assert sp.diff(A1, s, M).subs(s, root) != 0
        for order in range(M):
            assert sp.diff(A1, s, order).subs(s, root) == 0

    A0, B0, G0 = alpha * R ** (2 * n), beta * R ** (5 * n), gamma * R ** (3 * n + 1)
    B1 = sp.Rational(5, 2) * beta / alpha * R ** (3 * n) * A1
    Z = -4 * eta * (s - m) / (delta**2 * (s - a) ** 2 * (s - b) ** 2)
    G1 = G0 * Z + sp.Rational(w, p) * (G0 / A0) * A1
    U_P = sp.expand(s**2 * A1 - p * A0)
    U_Q = sp.expand(s**2 * B1 - q * B0)
    U_W = sp.cancel(s**2 * G1 - w * G0)
    assert sp.degree(U_P, s) <= 12 * n - 1
    assert sp.cancel(U_Q - sp.Rational(5, 2) * beta / alpha * R ** (3 * n) * U_P) == 0
    assert sp.degree(U_Q, s) <= 30 * n - 1
    assert sp.degree(U_W, s) <= 18 * n + 5

    # Exact first power and Jacobian rows.
    R1 = sp.expand(2 * B0 * B1 - 5 * lam * A0**4 * A1)
    E1 = sp.expand(
        (w - 1) * sp.diff(A0, s) * G1
        - p * A0 * sp.diff(G1, s)
        + w * sp.diff(A1, s) * G0
        - (p - 1) * A1 * sp.diff(G0, s)
    )
    assert sp.cancel(R1) == 0
    assert sp.cancel(E1 - 2 * kappa * B0) == 0

    A2 = 0
    B2 = sp.Rational(15, 8) * lam * alpha**3 / beta * R**n * A1**2
    R2 = sp.expand(
        2 * B0 * B2 + B1**2 - lam * (5 * A0**4 * A2 + 10 * A0**3 * A1**2)
    )
    assert sp.cancel(R2) == 0

    V = (
        sp.Rational(6 * n + 1, 4 * n * alpha) * A1 * gamma * Z / R ** (2 * n - 1)
        + sp.Rational(w, p)
        * sp.Rational(n + 1, 4 * n)
        * gamma
        / alpha**2
        * A1**2
        / R ** (4 * n - 1)
    )
    G2 = sp.cancel(R ** (3 * n) * V)
    assert sp.denom(G2) == 1
    E2 = sp.cancel(
        (w - 2) * sp.diff(A0, s) * G2
        - p * A0 * sp.diff(G2, s)
        + (w - 1) * sp.diff(A1, s) * G1
        - (p - 1) * A1 * sp.diff(G1, s)
        - 2 * kappa * B1
    )
    assert E2 == 0
    return sp.degree(A1, s), sp.degree(B2, s), sp.degree(G2, s)


if __name__ == "__main__":
    cases = [
        (2, 2, 5, 1, 1, 1, 1, -4, 0),
        (3, -1, 2, 1, 1, 2, 1, -12, 4),
    ]
    for case in cases:
        print("PASS:", case[:3], check_case(*case))
    print("LIMIT: R_(D+2), lower membership rows, and later rows are not checked")
