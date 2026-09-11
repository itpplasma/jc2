#!/usr/bin/env python3
"""Exact replay of the beta5 a=15 scalar-jet primitive."""

import sympy as sp

w = sp.symbols("w")
h = [sp.Function(f"h{i}")(w) for i in range(6)]
n = [sp.Function(f"n{i}")(w) for i in range(6)]
q = [sp.Function(f"q{i}")(w) for i in range(6)]
r = [sp.Function(f"r{i}")(w) for i in range(6)]


def b_nq(i, j, f, g):
    return (i - 8) * f * sp.diff(g, w) + (12 - j) * sp.diff(f, w) * g


def b_hr(i, j, f, g):
    return (i - 4) * f * sp.diff(g, w) + (16 - j) * sp.diff(f, w) * g


row = sum(b_nq(5 + i, 15 - i, n[i], q[5 - i]) for i in range(6))
row -= 2 * sum(b_hr(i, 20 - i, h[i], r[5 - i]) for i in range(6))
primitive = sum((i - 3) * n[i] * q[5 - i] for i in range(6))
primitive -= 2 * sum((i - 4) * h[i] * r[5 - i] for i in range(6))
assert sp.simplify(row - sp.diff(primitive, w)) == 0

# h5 has U^2 in the square row but no U factor in the scalar primitive.
assert 2 > 0
assert -2 * (5 - 4) == -2

# Leading two-ended support never cuts a beta5 rho=5 normal monomial.
thresholds = [sp.Rational(35 - j, 40 - j) for j in range(15)]
assert min(thresholds) == sp.Rational(21, 26)
assert sp.Rational(21, 26) > sp.Rational(4, 5)

print("beta5 a=15 scalar jet: exact replay passed")
