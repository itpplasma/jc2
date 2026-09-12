#!/usr/bin/env python3
"""Exact replay of the scalar-coincidence Sigma divisibility lemma."""

import sympy as sp


x, w, gamma = sp.symbols("x w gamma")


def reduce_gamma(expression):
    numerator, denominator = sp.together(sp.expand(expression)).as_numer_denom()
    remainder = sp.Poly(numerator, gamma).rem(sp.Poly(gamma**3 - 36, gamma))
    return sp.cancel(remainder.as_expr() / denominator)


def leading_data(D, T):
    G = sp.expand(D * T**3)
    r = sp.expand(D)
    q = sp.expand(gamma * D * T)
    n = sp.expand(gamma**2 * D * T**2 / 6)
    return G, r, q, n


def sigma_coefficient(delta, rho, D, T):
    """[x^rho]K on the S=1 saturated leading locus."""
    return sp.expand(
        sp.Rational(5, 6)
        * gamma**2
        * (
            (rho - delta) * D * sp.diff(D, w) * T**2
            + (3 * rho - 4 * delta) * D**2 * T * sp.diff(T, w)
        )
    )


def sigma_transport(H, Z, delta, k):
    return sp.expand(
        (x * sp.diff(H, x) - delta * H) * sp.diff(Z, w)
        - sp.diff(H, w) * x * sp.diff(Z, x)
        + k * sp.diff(H, w) * Z
    )


def source_invariant(value, beta, alpha):
    z, t, zeta = sp.symbols("z t zeta")
    chart = sp.expand(value.subs({x: z**beta, w: z ** (beta - alpha) * t}))
    transformed = sp.expand(
        chart.subs({z: zeta * z, t: zeta**alpha * t}, simultaneous=True)
    )
    difference = sp.Poly(transformed - chart, zeta)
    return difference.rem(sp.Poly(zeta**beta - 1, zeta)).is_zero


def main():
    # Scalar coincidence: k=rho=5delta/4.  The indicial exponents for
    # m=1,...,rho-1 are 1,3/4,1/2,1/4.  A primitive G cannot absorb the
    # denominators of the last three exponents.
    delta, rho, k = 4, 5, 5
    G0 = w**5 * (w - 1)
    multiplicities = (5, 1)
    exponents = tuple(sp.Rational(rho - m, delta) for m in range(1, rho))
    assert exponents == (1, sp.Rational(3, 4), sp.Rational(1, 2), sp.Rational(1, 4))
    assert all(
        not all((e * multiplicity).q == 1 for multiplicity in multiplicities)
        for e in exponents[1:]
    )

    # The surviving exponent one is the exact tangent kernel, for arbitrary
    # polynomial H(x,w), not just for H independent of x.
    H = G0 + x * (w**2 + 1) + x**2 * (2 * w + 3)
    assert sigma_transport(H, x * H, delta, k) == 0
    z5 = w**3 + 2 * w + 1
    Z = x * H + x**rho * z5
    Lrho = sp.Poly(sigma_transport(H, Z, delta, k), x).coeff_monomial(x**rho)
    assert sp.rem(Lrho, G0, w) == 0
    assert sp.factor(Lrho) == -delta * G0 * sp.diff(z5, w)

    # Shared-factor/zero-resultant scalar test.  G is primitive (multiplicity
    # gcd one) and gcd(G,r) is nonconstant, yet the Sigma coefficient is G
    # divisible exactly as the lemma predicts.
    D = w * (w - 1)
    T = w
    G, r, q, n = leading_data(D, T)
    assert sp.degree(sp.gcd(G, r), w) > 0
    assert sp.gcd(4, 1) == 1
    assert reduce_gamma(n**2 - G * q) == 0
    assert reduce_gamma(q**3 - 36 * G * r**2) == 0
    K = reduce_gamma(sigma_coefficient(delta, rho, D, T))
    assert sp.rem(K, G, w) == 0

    # Non-scalar, nonresonant hostile leading family.  It is source invariant
    # in x=z^5,w=z^4 t, has a pure-monomial proper-power infinity head, and
    # remains zero-resultant, but G does not divide K.
    delta, rho = 4, 6
    D = w * (w - 1)
    T = w**3
    G, r, q, n = leading_data(D, T)
    K = reduce_gamma(sigma_coefficient(delta, rho, D, T))
    assert sp.degree(sp.gcd(G, r), w) > 0
    assert sp.rem(K, G, w) != 0
    assert sp.factor(sp.cancel(K / G)) == 5 * gamma**2 * (5 * w - 4) / (3 * w**3)
    for value in (G, r, q, n):
        assert source_invariant(value, beta=5, alpha=1)
    assert reduce_gamma(n**2 - G * q) == 0
    assert reduce_gamma(q**3 - 36 * G * r**2) == 0

    # Non-scalar resonant hostile family: T does not divide D although K/G
    # is polynomial.  This keeps the resonant alternative separate instead
    # of silently applying the scalar factor criterion to it.
    delta, rho = 28, 36
    D = w**4 * (1 + w**29)
    T = w**8
    G, r, q, n = leading_data(D, T)
    K = reduce_gamma(sigma_coefficient(delta, rho, D, T))
    assert sp.rem(D, T, w) != 0
    assert sp.rem(K, G, w) == 0
    assert sp.factor(sp.cancel(K / G)) == sp.Rational(580, 3) * gamma**2 * w**24
    assert reduce_gamma(n**2 - G * q) == 0
    assert reduce_gamma(q**3 - 36 * G * r**2) == 0
    for value in (G, r, q, n):
        assert source_invariant(value, beta=57, alpha=29)

    print("scalar-coincidence Sigma divisibility: exact replay passed")
    print("scalar zero-resultant case: G divides K")
    print("non-scalar nonresonant case: G does not divide K")
    print("non-scalar resonant case: K/G polynomial although T does not divide D")


if __name__ == "__main__":
    main()
