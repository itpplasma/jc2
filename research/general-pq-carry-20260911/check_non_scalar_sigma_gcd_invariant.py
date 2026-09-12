#!/usr/bin/env python3
"""Independent exact replay of the non-scalar Sigma gcd invariant."""

from math import gcd

import sympy as sp


w = sp.symbols("w")
gamma = sp.symbols("gamma", nonzero=True)


def divides(poly, value):
    return sp.rem(sp.Poly(sp.expand(value), w), sp.Poly(sp.expand(poly), w)).is_zero


def sigma_leading(D, T, delta, rho):
    """Exact [x^rho]K on the saturated S=1 leading locus."""
    return sp.expand(
        sp.Rational(5, 6)
        * gamma**2
        * (
            (rho - delta) * D * sp.diff(D, w) * T**2
            + (3 * rho - 4 * delta) * D**2 * T * sp.diff(T, w)
        )
    )


def main():
    # Independent symbolic order-rho replay.  For residual Z=x^rho*z(w),
    # [x^rho]L_H(Z) is -delta*G*z' + (k-rho)G'*z.
    x = sp.symbols("x")
    delta, rho, k = 7, 9, 11
    G = w**3 * (w - 1)
    H = G + x * (w**2 + 1)
    z = w**4 + 2 * w + 3
    Z = x**rho * z
    L = (
        (x * sp.diff(H, x) - delta * H) * sp.diff(Z, w)
        - sp.diff(H, w) * x * sp.diff(Z, x)
        + k * sp.diff(H, w) * Z
    )
    coefficient = sp.Poly(sp.expand(L), x).coeff_monomial(x**rho)
    expected = -delta * G * sp.diff(z, w) + (k - rho) * sp.diff(G, w) * z
    assert sp.expand(coefficient - expected) == 0

    # The congruence's exact coefficient-free obstruction is gcd(G,G')|K.
    J = sp.gcd(G, sp.diff(G, w))
    assert J == w**2
    K_good = -(k - rho) * sp.diff(G, w) * z + G * (w + 1)
    assert divides(J, K_good)
    # A right-hand side outside this ideal cannot be repaired by any choice
    # of z_rho in the congruence G' z_rho = -K/(k-rho) mod G.
    K_bad = K_good + w
    assert not divides(J, K_bad)

    # Resonant leading family: it has G|K, although T does not divide D.
    for a in (1, 2):
        minimum = 4 * a + 1
        for M in range(1, 5):
            Ldeg = minimum + M * (28 * a - 1)
            while gcd(Ldeg, 28 * a) != 1:
                Ldeg += 1
            delta = 28 * a
            rho = 36 * a
            T = w ** (8 * a)
            D = w ** (4 * a) * (1 + w**Ldeg)
            G = sp.expand(D * T**3)
            K = sigma_leading(D, T, delta, rho)
            ratio = sp.factor(sp.cancel(K / G))
            assert ratio == sp.Rational(20 * a * Ldeg, 3) * gamma**2 * w ** (
                Ldeg - 4 * a - 1
            )
            assert divides(G, K)
            J = sp.gcd(G, sp.diff(G, w))
            assert J == w ** (28 * a - 1)
            assert divides(J**M, K)
            assert sp.rem(D, T, domain=sp.QQ) != 0
            assert sp.rem(D, T * w, domain=sp.QQ) != 0

            # A T-prime can be resonant for at most one Sigma order: the
            # coefficient c_rho is affine with positive slope d+3*t.
            d_pi, t_pi = 4 * a, 8 * a
            rho_1, rho_2 = 36 * a, 37 * a
            c1 = (rho_1 - delta) * d_pi + (3 * rho_1 - 4 * delta) * t_pi
            c2 = (rho_2 - delta) * d_pi + (3 * rho_2 - 4 * delta) * t_pi
            assert c1 == 0
            assert c2 != 0
            assert c2 - c1 == (rho_2 - rho_1) * (d_pi + 3 * t_pi)
            # At the nonresonant order the exact valuation is d-t-1<0,
            # so this family cannot satisfy G|K at both orders.
            K2 = sigma_leading(D, T, delta, rho_2)
            assert not divides(G, K2)

            # The natural primitive source chart fixes x and w under its
            # deck action, so these polynomial leading data are source-fixed.
            beta = Ldeg + 28 * a
            alpha = Ldeg
            zvar, tvar, zeta = sp.symbols("zvar tvar zeta")
            chart = lambda value: sp.expand(
                value.subs({w: zvar ** (beta - alpha) * tvar})
            )
            for value in (D, T, G, K):
                transformed = chart(value).subs(
                    {zvar: zeta * zvar, tvar: zeta**alpha * tvar},
                    simultaneous=True,
                )
                reduced = sp.rem(
                    sp.Poly(sp.expand(transformed - chart(value)), zeta),
                    sp.Poly(zeta**beta - 1, zeta),
                )
                assert reduced.is_zero

    print("non-scalar Sigma gcd invariant: exact replay passed")
    print("order-rho congruence and gcd(G,G') obstruction: verified")
    print("resonant family: G|K and gcd(G,G')^M|K for M=1..4")
    print("T does not divide D or T*rad(T); source-chart replay passed")


if __name__ == "__main__":
    main()
