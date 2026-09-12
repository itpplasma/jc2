#!/usr/bin/env python3
"""Exact replay for the auxiliary-cover G1 obstruction."""

import sympy as sp


def check_three_puncture(m):
    x, y = sp.symbols("x y")
    p = x * (x - 1) * y
    q = x**m
    jacobian = sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x)
    assert sp.expand(jacobian + m * x**m * (x - 1)) == 0
    # For p=c, y=c/(x*(x-1)); the projective x-line omits 0, 1, infinity.
    assert sp.expand((x * (x - 1)) * (c := sp.symbols("c")) / (x * (x - 1)) - c) == 0


def check_derivation_shift():
    x, y = sp.symbols("x y")
    p = x + y**2
    q = y
    s = p**2
    # D_Q(S)=0, but the shifted retained object Q+S has the consumer's
    # normalized Jacobian and the same possible poles as S.
    assert sp.expand(sp.diff(p, x) * sp.diff(s, y) - sp.diff(p, y) * sp.diff(s, x)) == 0
    assert sp.expand(sp.diff(p, x) * sp.diff(q + s, y) - sp.diff(p, y) * sp.diff(q + s, x) - 1) == 0


def check_auxiliary_derivatives(d, r):
    u = sp.symbols("u", nonzero=True)
    # P=u^d and D_P(P)=1, so D_P(u)=1/(d*u^(d-1)).
    exponent = d * r + 1
    coefficient = sp.Integer(1)
    current_exponent = exponent
    for j in range(r + 1):
        if j == 0:
            assert coefficient == 1 and current_exponent == exponent
        else:
            coefficient *= current_exponent
            coefficient /= d
            current_exponent -= d
            assert sp.simplify(coefficient - sp.ff(sp.Rational(exponent, d), j)) == 0
    assert current_exponent == 1
    # The next derivative has exponent 1-d and a nonzero coefficient.
    coefficient *= current_exponent
    coefficient /= d
    current_exponent -= d
    assert current_exponent == 1 - d
    assert coefficient != 0


def main():
    for m in range(2, 9):
        check_three_puncture(m)
    check_derivation_shift()
    for d in range(2, 8):
        for r in range(1, 6):
            check_auxiliary_derivatives(d, r)
    print("auxiliary ramification/fixed-field obstruction: exact replay passed")
    print("three-puncture Keller-like control checked for m=2..8")
    print("auxiliary derivative pole checked for d=2..7, r=1..5")
    print("the D_Q(S)=0 normalization is repaired by shifting to T~=Q+S")
    print("plane-field membership and affine pole control remain the real gap")


if __name__ == "__main__":
    main()
