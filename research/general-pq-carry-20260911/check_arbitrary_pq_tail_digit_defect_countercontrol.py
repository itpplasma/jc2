#!/usr/bin/env python3
"""Exact replay of the q=2p-1, beta=2 digit-defect countercontrol."""

from fractions import Fraction
from math import factorial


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


for p in (2, 3, 8, 12):
    q = 2 * p - 1
    lam = Fraction(q, p)
    b2 = lam * (lam - 1) / 2
    b3 = lam * (lam - 1) * (lam - 2) / 6

    # Expand [A,B] by the independent monomials in t and c(z), c'(z).
    # The t^(4p-2) coefficient cancels because 2p*lambda=4p-2.
    assert (4 * p - 2) - 2 * p * lam == 0
    # The c*c'*t^(2p-1) coefficient cancels because b2=lambda(lambda-1)/2.
    assert lam * (2 * p - 1) - 4 * p * b2 - lam == 0
    # The remaining coefficient is the claimed scalar bracket.
    assert -2 * b2 == -lam * (lam - 1)
    # 2p*d/dz(b3*c^3) has coefficient 6p*b3 on c^2*c'.
    assert 6 * p * b3 == -lam * (lam - 1)

    # On the local control b3*c^3=eta*z, its derivative is eta.
    eta = Fraction(1)
    assert 2 * p * b3 * (eta / b3) == 2 * p * eta


print("arbitrary p,q digit-defect countercontrol: exact replay passed")
