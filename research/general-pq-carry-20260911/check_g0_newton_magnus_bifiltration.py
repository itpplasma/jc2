#!/usr/bin/env python3
"""Exact replay for the Newton--Magnus bifiltration identities."""

import sympy as sp


def generalized_binomial(alpha, m):
    return sp.prod(alpha - i for i in range(m)) / sp.factorial(m)


def check_moment_recurrence():
    X = sp.symbols("X")
    for p in range(2, 9):
        for r in range(-7, 13):
            for m in range(0, 8):
                left = r * generalized_binomial(sp.Rational(r, p), m) * X**r
                right = p * (m * generalized_binomial(sp.Rational(r, p), m)
                              + (m + 1) * generalized_binomial(sp.Rational(r, p), m + 1)) * X**r
                assert sp.simplify(left - right) == 0


def check_multi_digit_coefficient():
    D = sp.symbols("D", nonzero=True)
    C0, C1, C2 = sp.symbols("C0 C1 C2")
    p = 4
    E = C0*D**(-p) + C1*D**(1-p) + C2*D**(2-p)
    for m in range(0, 6):
        expanded = sp.expand(E**m)
        for i0 in range(m + 1):
            for i1 in range(m - i0 + 1):
                i2 = m - i0 - i1
                expected = (sp.factorial(m)/(sp.factorial(i0)*sp.factorial(i1)*sp.factorial(i2))
                            * C0**i0 * C1**i1 * C2**i2
                            * D**(-p*i0 + (1-p)*i1 + (2-p)*i2))
                assert sp.expand(expanded - expected).coeff(C0, i0).coeff(C1, i1).coeff(C2, i2) == 0


def main():
    check_moment_recurrence()
    check_multi_digit_coefficient()
    print("G0 Newton--Magnus bifiltration: exact replay passed")
    print("factorial-moment recurrence checked for p=2..8, r=-7..12, m=0..7")
    print("multi-digit multinomial/carry expansion checked through m=5")
    print("unique-face filter is conditional; tied-face kernel remains open")


if __name__ == "__main__":
    main()
