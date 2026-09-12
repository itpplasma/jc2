#!/usr/bin/env python3
"""Exact replay of the pure-monomial infinity balance countercontrol."""

import sympy as sp


x, w, gamma = sp.symbols("x w gamma")


def reduce_gamma(expr):
    numerator, denominator = sp.fraction(sp.together(expr))
    remainder = sp.Poly(numerator, gamma, domain="EX").rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


for M in range(1, 7):
    T = w ** (2 * M) - 1
    E = w ** (2 * M) * (w ** (3 * M) - 2)
    D = T**2 * E**2
    G = D * T**3
    r = D
    q = gamma * D * T
    c = gamma**2 / 6
    n = c * D * T**2

    assert sp.gcd(T, E) == 1
    assert sp.degree(G, w) == 20 * M
    assert sp.degree(D, w) == 14 * M
    assert sp.degree(n, w) == 18 * M
    assert sp.degree(q, w) == 16 * M
    assert T.subs(w, 0) != 0
    assert sp.diff(E, w, 2 * M).subs(w, 0) != 0
    assert E.subs(w, 0) == 0

    assert reduce_gamma(q**3 - 36 * G * r**2) == 0
    assert reduce_gamma(n**2 - G * q) == 0

    L = T * E
    K = gamma**2 / 3 * E
    U = n + x**M * L
    Qbar = q + x**M * K
    V = r
    assert reduce_gamma(U**2 - (G * Qbar + x ** (2 * M) * V)) == 0

    Nhat = x ** (2 * M) * U
    Qhat = x ** (4 * M) * Qbar
    Rhat = x ** (6 * M) * V
    assert reduce_gamma(Nhat**2 - (G * Qhat + Rhat)) == 0

    assert sp.Poly(G, x, w).total_degree() == 20 * M
    assert sp.Poly(n, x, w).total_degree() == 18 * M
    assert sp.Poly(x**M * L, x, w).total_degree() == 8 * M
    assert sp.Poly(q, x, w).total_degree() == 16 * M
    assert sp.Poly(x**M * K, x, w).total_degree() == 6 * M
    assert sp.Poly(Nhat, x, w).total_degree() == 20 * M
    assert sp.Poly(x ** (3 * M) * L, x, w).total_degree() == 10 * M
    assert sp.Poly(Qhat, x, w).total_degree() == 20 * M
    assert sp.Poly(x ** (5 * M) * K, x, w).total_degree() == 10 * M
    assert sp.Poly(Rhat, x, w).total_degree() == 20 * M

    B = (
        (x * sp.diff(U, x) - 6 * M * U) * sp.diff(Qbar, w)
        - sp.diff(U, w) * (x * sp.diff(Qbar, x) - 8 * M * Qbar)
        - 2
        * (
            (x * sp.diff(G, x) - 4 * M * G) * sp.diff(V, w)
            - sp.diff(G, w) * (x * sp.diff(V, x) - 10 * M * V)
        )
    )
    b0 = sp.Poly(sp.expand(B), x).coeff_monomial(1)
    bM = sp.Poly(sp.expand(B), x).coeff_monomial(x**M)
    assert reduce_gamma(b0) == 0
    expected = 7 * M * gamma * T**3 * E**2 * (
        7 * E * sp.diff(T, w) + 2 * T * sp.diff(E, w)
    )
    assert reduce_gamma(bM - expected) == 0
    assert expected != 0
    assert 7 * M < 20 * M


print("pure-monomial infinity balance countercontrol: exact replay passed")
