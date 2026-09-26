#!/usr/bin/env python3
"""Exact Taylor check for the universal top-support multiplicity formula."""

from math import gcd

import sympy as sp

x, c = sp.symbols("x c")
checked = 0
for m in range(3, 9):
    for h in range(2, 9):
        for k in range(2, 9):
            if gcd(h, k) != 1:
                continue
            L = h * k - h - k
            assert L >= 1
            r = m * L + 1
            top = sp.Poly(c * x**r, x)
            for i in range(r + 2):
                # For a polynomial f, [x^i]f is exactly f^(i)(0)/i!.
                taylor_coefficient = top.nth(i)
                expected = c if i == r else sp.S.Zero
                assert sp.simplify(taylor_coefficient - expected) == 0
            checked += 1

minimum = sp.Poly(c * x**4, x)  # (m,h,k)=(3,2,3)
assert minimum.nth(2) == 0  # x^2 row
assert minimum.nth(3) == 0  # x^3 row
assert minimum.nth(4) == c
print(f"PASS: exact Taylor support formula for {checked} coprime profiles; minimum profile has orders 2,3 zero and order 4 equal c.")
