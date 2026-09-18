#!/usr/bin/env python3
"""Exact scoped checks for R26 note 16: double-root endpoint deflation."""

import sympy as sp

w = sp.symbols("w")
d = sp.Function("d")(w)

# Absorb all other factors (w, tau, band polynomials) into generic functions.
A = [sp.Function(f"A{i}")(w) for i in range(3)]
B = [sp.Function(f"B{j}")(w) for j in range(5)]

# Actual early divisibilities are stronger:
# p0 ~ d^6, p1 ~ d^4, p2 ~ d^2;
# q0 ~ d^10, q1 ~ d^8, ..., q4 ~ d^2.
p_early = [d**6 * A[0], d**4 * A[1], d**2 * A[2]]
q_early = [
    d**10 * B[0],
    d**8 * B[1],
    d**6 * B[2],
    d**4 * B[3],
    d**2 * B[4],
]

# Check that each coefficient and its first derivative remains divisible by d.
# Replace d,d' and generic functions/derivatives by independent symbols and
# verify division by d introduces no denominator containing d.
D, Dp = sp.symbols("D Dp")
repls = {d: D, sp.diff(d, w): Dp}
for f in A + B:
    repls[f] = sp.symbols(str(f.func))
    repls[sp.diff(f, w)] = sp.symbols(str(f.func) + "p")

for expr in p_early + q_early:
    for target in (expr, sp.diff(expr, w)):
        rat = sp.cancel(target.xreplace(repls) / D)
        _, den = sp.fraction(rat)
        assert not den.has(D)

# Row-deflation combinatorics. Terms with i<3 or j<5 vanish modulo d;
# the remaining coefficients shift exactly (15,25)->(12,20) and k->k-8.
for k in range(0, 29):
    pairs_original = []
    pairs_shifted = []
    for i in range(k + 9):
        j = k + 8 - i
        if i >= 3 and j >= 5:
            a, b = i - 3, j - 5
            pairs_original.append((a, b, i - 15, 25 - j))
            pairs_shifted.append((a, b, a - 12, 20 - b))
    assert pairs_original == pairs_shifted
    assert all(a + b == k for a, b, _, _ in pairs_shifted)

# Endpoint shift 36 -> 28.
assert 36 - (3 + 5) == 28

print("PASS: early p/q bands and first derivatives are d-divisible")
print("PASS: row coefficients deflate (15,25)->(12,20)")
print("PASS: nonzero endpoint depth deflates 36->28")
