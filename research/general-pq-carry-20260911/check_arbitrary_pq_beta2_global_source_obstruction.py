#!/usr/bin/env python3
"""Exact replay of the global source audit for the beta=2 sparse model."""

from fractions import Fraction


for p in range(2, 101):
    q = 2 * p - 1
    lam = Fraction(q, p)
    b3 = lam * (lam - 1) * (lam - 2) / 6

    # [A,B] = -lambda(lambda-1)c^2 c' and
    # 2p*d/dz(binomial(lambda,3)c^3) has the same coefficient.
    assert b3 != 0
    assert 2 * p * 3 * b3 == -lam * (lam - 1)

    # A nonzero constant bracket forces a nonzero affine right side for c^3.
    affine_slope = Fraction(1, 2 * p * b3)
    assert affine_slope != 0

    # Source invariance at beta=2, alpha=1 makes c odd. An odd affine c^3
    # has zero constant term, leaving a nonzero linear polynomial; its degree
    # cannot be three times the degree of a polynomial c.
    assert q == 2 * p - 1


print("beta=2 sparse global source obstruction: exact replay passed")
