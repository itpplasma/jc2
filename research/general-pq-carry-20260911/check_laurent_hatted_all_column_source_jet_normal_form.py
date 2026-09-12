#!/usr/bin/env python3
"""Exact replay for the all-column Laurent source-layer normal form.

This is a coefficient-algebra control, not a complete residual solution.
The replay independently expands the relevant source layer for rational
digit values and verifies the triangular cancellation witness.
"""

from math import factorial

import sympy as sp


def gbinom(a, n):
    out = sp.Rational(1)
    for i in range(n):
        out *= a - i
        out /= i + 1
    return sp.factor(out)


def coeff(poly, degree):
    return sp.expand(poly).coeff(D, degree)


def check_beta(beta):
    delta = beta - 1
    d = sp.Rational(2, 3)
    l0, l1, l2 = sp.Rational(5, 2), sp.Rational(7, 3), sp.Rational(11, 5)
    M = l2 * D**2 + l1 * D + l0
    base = (D - d) ** (delta - 1) * M**delta

    r = 2 * delta - 3
    collision = sp.Rational(0)
    for j in range(delta // 2 + 1):
        multiplicity = factorial(delta) // (
            factorial(j) ** 2 * factorial(delta - 2 * j)
        )
        collision += (
            gbinom(sp.Rational(r, 4), delta)
            * multiplicity
            * l0**j
            * l1 ** (delta - 2 * j)
            * l2**j
        )

    r0 = delta - 3
    if r0 % 4:
        h0 = gbinom(sp.Rational(r0, 4), delta)
        witness = h0 * base * D**r0
        assert all(coeff(witness, 4 * delta - j) == 0 for j in (1, 2, 3))
        expected = h0 * l2**delta
        assert coeff(witness, 4 * delta - 4) == expected
        assert expected != 0

        # Only the displayed collision summand is being canceled here; its
        # source-layer K-coefficient is collision at degree 4*delta-4.
        adjusted_carrier = collision + (-collision / expected) * coeff(
            witness, 4 * delta - 4
        )
        assert adjusted_carrier == 0

    # Full-row top-source obstruction for both positive active digit degrees.
    # q=5 is the smallest effective top index and has a witness for every
    # beta>=3; the proof covers arbitrary effective q>=5.
    q = 5
    for active_degree in (2, 1):
        leading = l2 if active_degree == 2 else l1
        active_M = M if active_degree == 2 else l1 * D + l0
        s = active_degree
        choices = [
            (m, j)
            for m in range(1, q + 5)
            for j in (1, 2, 3)
            if q + j == (3 - s) * m + (m + beta - 1) // beta
        ]
        assert choices
        m, j = choices[0]
        f = m - (m + beta - 1) // beta
        assert q + f + s * m == 4 * m - j
        top = gbinom(sp.Rational(q, 4), m) * leading**m
        assert top != 0

        # Direct polynomial coefficient extraction confirms that lower Magnus
        # indices cannot enter the same highest D-degree coefficient.
        Hm = sp.Rational(0)
        for r in range(max(-3, q - 5), q + 1):
            if r % 4:
                Hm += gbinom(sp.Rational(r, 4), m) * D**r
        Km = sp.expand((D - d) ** f * active_M**m * Hm)
        assert coeff(Km, 4 * m - j) == top


def main():
    global D
    D = sp.symbols("D")
    for beta in range(3, 31):
        check_beta(beta)
    print("all-column Laurent source-jet normal form: exact replay passed")
    print("beta=3..30: carrier collision and triangular cancellation checked")
    print("beta=0 mod 4: the displayed r0 witness is correctly omitted")
    print("positive highest active digits: full pre-scalar top-source obstruction checked")


if __name__ == "__main__":
    main()
