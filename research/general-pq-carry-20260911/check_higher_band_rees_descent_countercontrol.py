#!/usr/bin/env python3
"""Exact replay of a higher-band Rees/plane-descent countercontrol."""

import sympy as sp


w, x, y, gamma = sp.symbols("w x y gamma")


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def main() -> None:
    cases = 0
    for M in range(1, 5):
        for k in range(4 * M + 1):
            cases += 1
            delta = 6 * M
            rho = 7 * M
            d = 3 * M
            g = 21 * M
            sdeg = 15 * M + k
            h = 3 * M + 3 * k

            T = w ** (2 * M) * (w ** (4 * M - k) + 1)
            D = w**h + 2
            G = sp.expand(D * T**3)
            r = D
            q = sp.expand(gamma * D * T)
            n = sp.expand(gamma**2 * D * T**2 / 6)

            assert sp.degree(G, w) == g
            assert sp.degree(n, w) == sdeg
            assert sp.degree(q, w) == 9 * M + 2 * k
            assert sp.degree(r, w) == h
            assert sp.gcd(sp.Poly(D, w), sp.Poly(T, w)).degree() == 0
            assert sp.gcd(sp.Poly(D, w), sp.Poly(sp.diff(D, w), w)).degree() == 0
            assert sp.Poly(G, w).coeff_monomial(w ** (6 * M)) != 0

            assert reduce_gamma(n**2 - G * q) == 0
            scalar = (
                (rho - 2 * delta) * n * sp.diff(q, w)
                + (3 * delta - 2 * rho) * sp.diff(n, w) * q
                + 2 * delta * G * sp.diff(r, w)
                - 2 * (4 * delta - 3 * rho) * sp.diff(G, w) * r
            )
            assert reduce_gamma(scalar) == 0

            # The marked endpoint has order 2d at w=0, but the Rees condition
            # at relative order 4delta fails on the constant term of D.
            Rhat = x ** (3 * rho) * D
            descended = sp.expand(x ** (-4 * delta) * Rhat.subs(w, x * y))
            expected = x ** (3 * k) * y**h + 2 * x ** (-3 * M)
            assert sp.expand(descended - expected) == 0
            assert sp.expand(descended).coeff(x, -3 * M) == 2

    assert cases == 44
    print("higher-band Rees-descent countercontrol: exact replay passed (44 cases)")


if __name__ == "__main__":
    main()
