#!/usr/bin/env python3
"""Exact arithmetic replay for the beta5 a=9 exterior-root obstruction."""

import sympy as sp

M, c = sp.symbols("M c", nonzero=True)

# Lowest coefficients in B_NQ(4,6;s1,q) and -2 B_HR(1,9;h1,D).
sq_multiplier = -4 * (2 * M) + 6 * M
hr_multiplier = -2 * 7 * (3 * M) / 3
assert sp.simplify(sq_multiplier) == -2 * M
assert sp.simplify(hr_multiplier) == -14 * M
assert sp.simplify(c * (sq_multiplier + hr_multiplier)) == -16 * M * c

# Once rad(U)|D, a cubic U supported on a squarefree quadratic has this list.
pairs = [(i, 3 - i) for i in range(4)]
g_pairs = [(6 * i + 1, 6 * (3 - i) + 1) for i in range(4)]
assert pairs == [(0, 3), (1, 2), (2, 1), (3, 0)]
assert g_pairs == [(1, 19), (7, 13), (13, 7), (19, 1)]

print("beta5 a=9 root-support reduction: exact replay passed")
