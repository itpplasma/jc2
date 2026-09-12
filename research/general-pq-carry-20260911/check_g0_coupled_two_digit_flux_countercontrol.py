#!/usr/bin/env python3
"""Exact replay for the coupled two-digit scalar-flux control."""

import sympy as sp


def generalized_binomial(r, n):
    return sp.prod(r - i for i in range(n)) / sp.factorial(n)


def canonical_rows(high):
    t, d, lam, mu = sp.symbols("t d lambda mu")
    D = t**2 + d
    C1, C0 = t, lam*t + mu
    coefficients = {
        -2: -(5*d**2*lam + 2*d**2 - 54*d*lam**4 - 45*d*lam**2*mu
              - 5*d*lam**2 - 12*d*lam*mu - 4*d*lam + 45*lam**3*mu
              + 5*lam**3 - 54*lam**2*mu**2 + 36*lam**2*mu + lam**2)
             /(243*lam**2),
        -1: (135*d*lam**4 + 108*d*lam**3 - 30*d*lam*mu + 5*d*lam
              - 12*d*mu + 2*d - 54*lam**4 + 135*lam**2*mu**2
              - 5*lam**2 + 24*lam*mu - 4*lam)/(243*lam**2),
        1: -(15*d*lam + 4*d - 15*lam**2 + 36*lam*mu - 12*lam)/(27*lam),
        2: (5*d*lam + 2*d - 45*lam**2*mu - 4*lam)/(27*lam**2),
        4: sp.Integer(1),
        5: sp.Integer(1),
    }
    raw = {k: sp.Integer(0) for k in range(-8, high + 1)}
    for r, coefficient in coefficients.items():
        for i in range(high + 10):
            for j in range(high + 10):
                block = 2*i + 3*j - r
                if -8 <= block <= high:
                    total = i + j
                    raw[block] += (coefficient * generalized_binomial(sp.Rational(r, 3), total)
                                   * sp.factorial(total)/(sp.factorial(i)*sp.factorial(j))
                                   * C1**i * C0**j)
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for block in range(high, 0, -1):
        quotient, remainder = sp.div(work[block], D, t, domain="EX")
        canonical[block] = sp.factor(remainder)
        work[block - 1] = sp.expand(work[block - 1] + quotient)
    return canonical


def main():
    rows6, rows8, rows10 = canonical_rows(6), canonical_rows(8), canonical_rows(10)
    t, d, lam, mu = sp.symbols("t d lambda mu")
    for block in (1, 2, 3):
        assert sp.expand(rows6[block] - rows8[block]) == 0
        assert sp.expand(rows8[block] - rows10[block]) == 0
    assert rows8[1] == 0 and rows8[2] == 0
    sigma = (5*d*lam + 2*d - 135*lam**5 - 162*lam**4 - 6*lam**2 - 4*lam)/(2187*lam**2)
    assert sp.expand(rows8[3] - sigma*t) == 0
    assert sp.expand(sigma.subs({lam: 1, mu: 0, d: 0}) + sp.Rational(307, 2187)) == 0
    assert lam != 0
    print("G0 coupled two-digit flux countercontrol: exact replay passed")
    print("complete common-Magnus support has R1=R2=0 and generic nonzero R3")
    print("first three canonical rows stable through cutoffs 6..10")
    print("scope: local coupled-flux control; source/endpoints/plane descent remain open")


if __name__ == "__main__":
    main()
