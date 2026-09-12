#!/usr/bin/env python3
"""Exact hostile control for the carrier-degree shortcut with moving D."""

import sympy as sp


def main():
    p, beta, a, m, q, k = 2, 3, 2, 5, 7, 1
    n, residue = divmod(a * m, beta)
    assert (n, residue) == (3, 1)
    assert q == p * (m - 1) - k
    assert 0 <= k <= n

    coefficient = (
        sp.binomial(sp.Rational(q, p), m)
        * sp.binomial(n, k)
        * (-1) ** (n - k)
    )
    assert coefficient == -sp.Rational(21, 256)

    z = sp.symbols("z")
    c, d, a7 = z, z ** -2, -sp.Rational(256, 21)
    carrier = sp.factor(a7 * coefficient * c ** m * d ** (n - k))
    assert carrier == z

    # The single q=7 column has no other residue-one carrier at R_2.
    candidates = []
    for mm in range(1, 30):
        nn, rr = divmod(a * mm, beta)
        if rr != 1:
            continue
        kk = p * (mm - 1) - q
        if 0 <= kk <= nn:
            candidates.append((mm, kk))
    assert candidates == [(m, k)]

    print("source-dependent-D carrier degree countercontrol: exact replay passed")
    print("p=2,beta=3,q=7: mixed c^5*d^2 carrier equals z")
    print("scope: method discriminator, not a pre-scalar/Keller survivor")


if __name__ == "__main__":
    main()
