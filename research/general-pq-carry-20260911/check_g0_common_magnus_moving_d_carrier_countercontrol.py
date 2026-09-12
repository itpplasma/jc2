#!/usr/bin/env python3
"""Exact replay for the common-Magnus moving-D G0 control."""

import sympy as sp


def generalized_binomial(r, n):
    return sp.prod(r - i for i in range(n)) / sp.factorial(n)


def canonical_rows(high):
    z, t, u = sp.symbols("z t u")
    D = t**3 + 2*t/(z*u**3)
    C0 = z*u*t**2 + u**-2 - sp.Rational(2, 3)
    raw = {k: sp.Integer(0) for k in range(-8, high + 1)}
    # A^(1/2)+A^(3/2) = sum_r sum_n binom(r/2,n) C0^n D^(r-2n).
    for r in (1, 3):
        for n in range(high + 10):
            block = 2*n - r
            if block <= high and block >= -8:
                raw[block] += generalized_binomial(sp.Rational(r, 2), n) * C0**n
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for block in range(high, 0, -1):
        quotient, remainder = sp.div(work[block], D, t, domain="EX")
        canonical[block] = sp.factor(remainder)
        work[block - 1] = sp.expand(work[block - 1] + quotient)
    return canonical


def main():
    rows6 = canonical_rows(6)
    rows8 = canonical_rows(8)
    rows10 = canonical_rows(10)
    z, t, u = sp.symbols("z t u")
    relation = 3*z**3*u**7 + 8*u**4 - 18
    expected_r1 = -relation/(48*u**4)
    assert sp.expand(rows8[1] - expected_r1) == 0
    assert sp.expand(rows8[2] - z**2*t/16) == 0
    # Stability of the first three blocks confirms that the added retained
    # binomial tail terms do not alter this exact low-block calculation.
    for block in (1, 2, 3):
        assert sp.expand(rows6[block] - rows8[block]) == 0
        assert sp.expand(rows8[block] - rows10[block]) == 0
    assert sp.expand(rows8[1].subs(relation, 0)) == 0
    assert rows8[2] != 0

    c = z*u
    f = u**-2 - sp.Rational(2, 3)
    reported_r3 = c*(45*f**2 + 60*f + 32)*t**2/576 - f**2*(f+2)/16
    assert sp.factor(rows8[3] - reported_r3) == t**2*z*relation/(128*u**3)
    print("G0 common-Magnus moving-D carrier countercontrol: exact replay passed")
    print("R1 vanishes on the algebraic source-root branch, while R2=z^2*t/16")
    print("complete retained binomial tails stable through canonical cutoff 6..10")
    print("scope: source-root hostile control; later rows/endpoints/plane descent remain open")


if __name__ == "__main__":
    main()
