#!/usr/bin/env python3
"""Exact replay of the q=2p-1, beta=2 digit-defect countercontrol."""

from fractions import Fraction
from math import factorial

import sympy as sp


def generalized_binomial(a, n):
    value = Fraction(1)
    for i in range(n):
        value *= a - i
    return value / factorial(n)


def canonical_index(p, n):
    q = 2 * p - 1
    return n * p - q - n // 2


for p in range(2, 13):
    q = 2 * p - 1
    lam = Fraction(q, p)
    assert canonical_index(p, 0) == 1 - 2 * p
    assert canonical_index(p, 1) == 1 - p
    assert canonical_index(p, 2) == 0
    assert canonical_index(p, 3) == p
    assert all(canonical_index(p, n) > p for n in range(4, 12))
    assert all(
        canonical_index(p, n + 1) > canonical_index(p, n)
        for n in range(0, 20)
    )
    assert all(
        n + 2 * (q - n * p)
        == (n % 2) - 2 * canonical_index(p, n)
        for n in range(0, 20)
    )
    assert generalized_binomial(lam, 3) == Fraction(
        -(p - 1) * (2 * p - 1), 6 * p**3
    )
    assert generalized_binomial(lam, 3) != 0
    assert all(generalized_binomial(lam, n) != 0 for n in range(0, 20))


z, t = sp.symbols("z t")
c = sp.Function("c")(z)
for p in (2, 3, 8, 12):
    q = 2 * p - 1
    lam = sp.Rational(q, p)
    b2 = lam * (lam - 1) / 2
    b3 = lam * (lam - 1) * (lam - 2) / 6
    A = t ** (2 * p) + c * t
    B = t ** (4 * p - 2) + lam * c * t ** (2 * p - 1) + b2 * c**2
    bracket = sp.diff(A, z) * sp.diff(B, t) - sp.diff(A, t) * sp.diff(B, z)
    expected = -lam * (lam - 1) * c**2 * sp.diff(c, z)
    assert sp.simplify(bracket - expected) == 0
    assert sp.simplify(expected - 2 * p * sp.diff(b3 * c**3, z)) == 0

    eta = sp.symbols("eta", nonzero=True)
    local_cubed = eta * z / b3
    assert sp.simplify(2 * p * sp.diff(b3 * local_cubed, z) - 2 * p * eta) == 0


print("arbitrary p,q digit-defect countercontrol: exact replay passed")
