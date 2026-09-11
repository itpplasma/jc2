#!/usr/bin/env python3
"""Exact arithmetic replay of the universal scalar convolution coefficients."""

from fractions import Fraction

checks = 0
for delta in range(1, 13):
    for rho in range(1, (5 * delta) // 3 + 1):
        k = 5 * delta - 3 * rho
        for i in range(k + 1):
            j = k - i
            assert 3 * delta - (2 * rho + j) == rho + i - 2 * delta
            assert 4 * delta - (3 * rho + j) == i - delta
            checks += 2

# Scalar equality k=0 recovers delta*(2Gr-nq/3).
for delta in range(3, 13, 3):
    rho = 5 * delta // 3
    assert rho - 2 * delta == -Fraction(delta, 3)

# beta5 corollaries.
delta = 4
assert 5 * delta - 3 * 5 == 5
assert [5 + i - 8 for i in range(6)] == [-3, -2, -1, 0, 1, 2]
assert 5 * delta - 3 * 6 == 2
assert [6 + i - 8 for i in range(3)] == [-2, -1, 0]
assert [-2 * (i - 4) for i in range(3)] == [8, 6, 4]

print(f"universal balance scalar integral: {checks} exact coefficient checks passed")
