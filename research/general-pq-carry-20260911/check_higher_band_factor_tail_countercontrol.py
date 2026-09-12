#!/usr/bin/env python3
"""Exact replay of a higher-band factor-tail countercontrol."""

import sympy as sp


w, x, y, gamma = sp.symbols("w x y gamma")


def reduce_gamma(expression):
    numerator, denominator = sp.together(sp.expand(expression)).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.cancel(remainder.as_expr() / denominator)


def bracket(H, U, Q, R, delta, rho):
    return sp.expand(
        (x * sp.diff(U, x) - (2 * delta - rho) * U) * sp.diff(Q, w)
        - sp.diff(U, w)
        * (x * sp.diff(Q, x) - (3 * delta - 2 * rho) * Q)
        - 2
        * (
            (x * sp.diff(H, x) - delta * H) * sp.diff(R, w)
            - sp.diff(H, w)
            * (x * sp.diff(R, x) - (4 * delta - 3 * rho) * R)
        )
    )


def leading_row(n, q, G, r, delta, rho):
    return sp.expand(
        (rho - 2 * delta) * n * sp.diff(q, w)
        + (3 * delta - 2 * rho) * sp.diff(n, w) * q
        + 2 * delta * G * sp.diff(r, w)
        - 2 * (4 * delta - 3 * rho) * sp.diff(G, w) * r
    )


def intermediate_row(n, q, u, v, M, delta, rho):
    """The x^M coefficient with H=G and R independent of x."""
    left_shift = 2 * delta - rho
    right_shift = 3 * delta - 2 * rho
    return sp.expand(
        (M - left_shift) * u * sp.diff(q, w)
        - left_shift * n * sp.diff(v, w)
        - (M - right_shift) * sp.diff(n, w) * v
        + right_shift * q * sp.diff(u, w)
    )


def main() -> None:
    cases = 0
    for M in range(1, 9):
        for f in range(M):
            cases += 1
            T = w ** (2 * M) - 1
            E = w ** (2 * M) * (w ** (3 * M) - 2)
            F = w**f + 3
            G = sp.expand(T**5 * E**2)
            r = sp.expand(T**2 * E**2 * F**6)
            q = sp.expand(gamma * T**3 * E**2 * F**4)
            n = sp.expand(gamma**2 * T**4 * E**2 * F**2 / 6)
            u = sp.expand(T * E * F**3)
            v = sp.expand(gamma**2 * E * F**5 / 3)
            H = G
            U = n + x**M * u
            Q = q + x**M * v
            delta = 4 * M
            rho = 2 * M

            assert [sp.degree(value, w) for value in (G, n, q, r)] == [
                20 * M,
                18 * M + 2 * f,
                16 * M + 4 * f,
                14 * M + 6 * f,
            ]
            assert sp.degree(G, w) == 20 * M
            assert sp.gcd(sp.Poly(T, w), sp.Poly(E, w)).degree() == 0
            assert sp.gcd(sp.Poly(T, w), sp.Poly(F, w)).degree() == 0
            assert sp.gcd(sp.Poly(E, w), sp.Poly(F, w)).degree() == 0
            assert sp.Poly(G, w).coeff_monomial(w ** (4 * M)) != 0
            assert sp.Poly(r, w).coeff_monomial(w ** (4 * M)) != 0

            assert reduce_gamma(n**2 - G * q) == 0
            assert reduce_gamma(q**3 - 36 * G * r**2) == 0
            assert reduce_gamma(U**2 - H * Q - x ** (2 * M) * r) == 0

            actual_leading = reduce_gamma(leading_row(n, q, G, r, delta, rho))
            assert actual_leading == 0
            actual = reduce_gamma(intermediate_row(n, q, u, v, M, delta, rho))
            expected = 7 * M * gamma * T**3 * E**2 * F**6 * (
                7 * E * F * sp.diff(T, w)
                - 4 * T * E * sp.diff(F, w)
                + 2 * sp.diff(E, w) * F * T
            )
            assert reduce_gamma(actual - expected) == 0
            assert actual != 0

            # At the marked order, the w^(4M) coefficient of r produces the
            # exact x^(-6M) pole after w=x*y; no leading-degree inference is
            # used here.
            assert sp.Poly(r, w).coeff_monomial(w ** (4 * M)) != 0

            # Independent full-bracket sanity checks for the two smallest
            # cases; the remaining cases use the exact coefficient formula
            # above to avoid expanding degree-160 polynomials unnecessarily.
            if (M, f) in ((1, 0), (2, 0), (2, 1)):
                B = bracket(H, U, Q, r, delta, rho)
                rows = sp.Poly(B, x)
                assert reduce_gamma(rows.coeff_monomial(1)) == 0
                assert reduce_gamma(rows.coeff_monomial(x**M) - actual) == 0

    assert cases == 36
    print("higher-band factor-tail countercontrol: exact replay passed (36 cases)")


if __name__ == "__main__":
    main()
