#!/usr/bin/env python3
"""Exact replay for the algebraic-tail recurrence countercontrol."""

import sympy as sp


def check_case(beta, p):
    t, c = sp.symbols("t c", nonzero=True)
    n = beta * p
    s = (t**n + c) ** sp.Rational(1, p)

    equation = sp.expand((t**n + c) * sp.diff(s, t) - beta * t ** (n - 1) * s)
    assert sp.simplify(equation) == 0

    # The infinite expansion has one nonzero term in each displayed position.
    for j in range(1, 8):
        exponent = -beta * (p * j - 1)
        coefficient = sp.binomial(sp.Rational(1, p), j) * c**j
        assert coefficient != 0
        assert sp.expand(coefficient * t**exponent).coeff(c, j) != 0

    def tail(N):
        if N % beta:
            return sp.Integer(0)
        scaled = N // beta + 1
        if scaled <= 0 or scaled % p:
            return sp.Integer(0)
        j = scaled // p
        return sp.binomial(sp.Rational(1, p), j) * c**j

    # Coefficient extraction from (3):
    # -(N+n-1+beta)T_(N+n-1)-c(N-1)T_(N-1)=0.
    for N in range(beta * (p - 1), beta * (p * 7 + 2)):
        recurrence = (
            -(N + n - 1 + beta) * tail(N + n - 1)
            - c * (N - 1) * tail(N - 1)
        )
        assert sp.simplify(recurrence) == 0


def main():
    cases = 0
    for beta in range(2, 8):
        for p in range(2, 8):
            check_case(beta, p)
            cases += 1
    print("algebraic-tail recurrence countercontrol: exact replay passed")
    print(f"(beta,p) cases checked: {cases}")
    print("infinite nonzero trivial-character tails satisfy a finite recurrence")


if __name__ == "__main__":
    main()
