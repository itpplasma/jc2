#!/usr/bin/env python3
"""Exact delayed fresh-jet kernel with source and marked Rees compatibility."""

import sympy as sp


x, w, y, z, t, gamma, c = sp.symbols("x w y z t gamma c")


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


def source_invariant(expression):
    # The primitive beta=2, alpha=1 source chart has x=z^2 and w=z*t.
    chart = sp.expand(expression.subs({x: z**2, w: z * t}, simultaneous=True))
    transformed = sp.expand(
        chart.subs({z: -z, t: -t}, simultaneous=True)
    )
    return sp.expand(transformed - chart) == 0


def main():
    delta, rho = 3, 2
    for power in range(1, 9):
        H = w ** (3 * power)
        V = gamma**2 * w**power / 6
        S = w ** (3 * power) + c * x**3
        U = sp.expand(H * V)
        Q = sp.expand(H * V**2 - x**2 * S)
        R = sp.expand(H * S)

        # Exact square lift and the leading saturated relations.
        assert reduce_gamma(U**2 - H * Q - x**2 * R) == 0
        G, n, q, r = H, U, sp.expand(H * V**2), sp.expand(H * w ** (3 * power))
        assert reduce_gamma(n**2 - G * q) == 0
        assert reduce_gamma(q**3 - 36 * G * r**2) == 0
        assert [sp.degree(value, w) for value in (G, n, q, r)] == [
            3 * power,
            4 * power,
            5 * power,
            6 * power,
        ]
        assert sp.Poly(G, w).coeff_monomial(w ** (3 * power)) == 1
        assert sp.Poly(r, w).coeff_monomial(w ** (6 * power)) == 1

        # Source-root covariance is exact, not inferred from endpoint weights.
        for value in (H, U, Q, R, G, n, q, r):
            assert source_invariant(value)

        # The marked normalization is the scalar-order one:
        # x^(3*rho) R followed by x^(-4*delta) and w=x*y.
        marked = sp.expand(x ** (3 * rho) * R)
        descended = sp.cancel(x ** (-4 * delta) * marked.subs(w, x * y))
        expected_rees = x ** (6 * power - 6) * y ** (6 * power)
        expected_rees += c * x ** (3 * power - 3) * y ** (3 * power)
        assert sp.expand(descended - expected_rees) == 0
        assert not descended.has(x**-1)

        # A symbolic arbitrary S exposes the exact weighted Euler invariant.
        arbitrary = sp.Function("arbitrary")(x, w)
        H0 = w ** (3 * power)
        V0 = gamma**2 * w**power / 6
        U0 = H0 * V0
        Q0 = H0 * V0**2 - x**2 * arbitrary
        R0 = H0 * arbitrary
        operator = reduce_gamma(bracket(H0, U0, Q0, R0, delta, rho))
        expected = sp.Rational(2, 3) * w ** (4 * power - 1) * (
            gamma**2 * x**2 + 9 * w ** (2 * power)
        ) * (
            w * sp.diff(arbitrary, w)
            + power * x * sp.diff(arbitrary, x)
            - 3 * power * arbitrary
        )
        assert reduce_gamma(operator - expected) == 0

        # The c*x^3 fresh jet is an exact delayed kernel: it is invisible at
        # order x^3 and remains invisible at every later order.
        assert reduce_gamma(bracket(H, U, Q, R, delta, rho)) == 0
        assert reduce_gamma(sp.diff(bracket(H, U, Q, R, delta, rho), c)) == 0
        assert reduce_gamma(
            sp.Poly(bracket(H, U, Q, R, delta, rho), x).coeff_monomial(x**3)
        ) == 0

    print("delayed fresh-jet/Rees countercontrol: exact replay passed")
    print("source chart: x=z^2, w=z*t; exact family powers: 1..8")
    print("marked Rees transform: x^(6m-6)y^(6m)+c*x^(3m-3)y^(3m)")
    print("all-order bracket: zero; delayed kernel: c*x^3")


if __name__ == "__main__":
    main()
