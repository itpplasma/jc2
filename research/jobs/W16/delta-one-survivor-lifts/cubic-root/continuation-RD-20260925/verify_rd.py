#!/usr/bin/env python3
"""Exact coefficient extraction for the cubic-root first forced R rows."""

from itertools import product

import sympy as sp


z, lam = sp.symbols("z lambda")
A = sp.symbols("A0:13")
B = sp.symbols("B0:19")
Ap = sum(A[i] * z**i for i in range(13))
Bp = sum(B[i] * z**i for i in range(19))
power_difference = sp.Poly(sp.expand(Bp**2 - lam * Ap**3), z)


def coefficient(n):
    return sp.expand(power_difference.coeff_monomial(z**n))


expected = {
    28: (
        2 * B[10] * B[18] + 2 * B[11] * B[17]
        + 2 * B[12] * B[16] + 2 * B[13] * B[15] + B[14] ** 2
        - lam * (
            3 * A[4] * A[12] ** 2 + 6 * A[5] * A[11] * A[12]
            + 6 * A[6] * A[10] * A[12] + 3 * A[6] * A[11] ** 2
            + 6 * A[7] * A[9] * A[12] + 6 * A[7] * A[10] * A[11]
            + 3 * A[8] ** 2 * A[12] + 6 * A[8] * A[9] * A[11]
            + 3 * A[8] * A[10] ** 2 + 3 * A[9] ** 2 * A[10]
        )
    ),
    29: (
        2 * B[11] * B[18] + 2 * B[12] * B[17]
        + 2 * B[13] * B[16] + 2 * B[14] * B[15]
        - lam * (
            3 * A[5] * A[12] ** 2 + 6 * A[6] * A[11] * A[12]
            + 6 * A[7] * A[10] * A[12] + 3 * A[7] * A[11] ** 2
            + 6 * A[8] * A[9] * A[12] + 6 * A[8] * A[10] * A[11]
            + 3 * A[9] ** 2 * A[11] + 3 * A[9] * A[10] ** 2
        )
    ),
    30: (
        2 * B[12] * B[18] + 2 * B[13] * B[17]
        + 2 * B[14] * B[16] + B[15] ** 2
        - lam * (
            3 * A[6] * A[12] ** 2 + 6 * A[7] * A[11] * A[12]
            + 6 * A[8] * A[10] * A[12] + 3 * A[8] * A[11] ** 2
            + 3 * A[9] ** 2 * A[12] + 6 * A[9] * A[10] * A[11]
            + A[10] ** 3
        )
    ),
    31: (
        2 * B[13] * B[18] + 2 * B[14] * B[17]
        + 2 * B[15] * B[16]
        - lam * (
            3 * A[7] * A[12] ** 2 + 6 * A[8] * A[11] * A[12]
            + 6 * A[9] * A[10] * A[12] + 3 * A[9] * A[11] ** 2
            + 3 * A[10] ** 2 * A[11]
        )
    ),
}

for n, expression in expected.items():
    assert sp.expand(coefficient(n) - expression) == 0, n

# The endpoint-deficit identity is checked by independently expanding the
# full finite powers and comparing coefficients D+j for all j=0,...,8.
D, w, p, q, h, k = 28, 8, 12, 18, 2, 3
assert D + w == h * q == k * p == 36


def endpoint_sum(coefficients, deficit_sum, endpoint, factors):
    total = 0
    for deficits in product(range(deficit_sum + 1), repeat=factors):
        if sum(deficits) != deficit_sum or any(v > endpoint for v in deficits):
            continue
        term = 1
        for value in deficits:
            term *= coefficients[endpoint - value]
        total += term
    return sp.expand(total)


for j in range(w + 1):
    m = D + j
    direct = coefficient(m)
    deficit = w - j
    formula = (
        endpoint_sum(B, deficit, q, h)
        - lam * endpoint_sum(A, deficit, p, k)
    )
    assert sp.expand(direct - formula) == 0, m

# A deliberate omission of a R29 term must fail the independent extraction.
mutated = expected[29] - 2 * B[13] * B[16]
assert sp.expand(coefficient(29) - mutated) == 2 * B[13] * B[16]

print("PASS: exact direct extraction of R28, R29, R30, and R31")
print("PASS: D=28, w=8, and the full endpoint degree identity")
print("PASS: mutated R29 omission detected")
print("LIMIT: no R/H/J solving or full-array verdict")
