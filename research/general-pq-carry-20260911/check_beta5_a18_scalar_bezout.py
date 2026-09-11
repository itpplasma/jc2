#!/usr/bin/env python3
"""Exact replay of the beta5 a=18 scalar Bezout identity."""

import sympy as sp

w = sp.symbols("w")
fs = [sp.Function(name)(w) for name in
      ("G", "h1", "h2", "n", "n1", "n2", "q", "q1", "q2", "r", "r1", "r2")]
G, h1, h2, n, n1, n2, q, q1, q2, r, r1, r2 = fs


def b_nq(i, j, f, g):
    return (i - 8) * f * sp.diff(g, w) + (12 - j) * sp.diff(f, w) * g


def b_hr(i, j, f, g):
    return (i - 4) * f * sp.diff(g, w) + (16 - j) * sp.diff(f, w) * g


row = (
    b_nq(6, 14, n, q2)
    + b_nq(7, 13, n1, q1)
    + b_nq(8, 12, n2, q)
    - 2 * (
        b_hr(0, 20, G, r2)
        + b_hr(1, 19, h1, r1)
        + b_hr(2, 18, h2, r)
    )
)
primitive = -2 * n * q2 - n1 * q1 + 8 * G * r2 + 6 * h1 * r1 + 4 * h2 * r
assert sp.simplify(row - sp.diff(primitive, w)) == 0

# Exact local countercontrol to the invalid D-divisibility shortcut.
q1v, n1v, r1v, h1v = 0, 0, 1, -1
assert -sp.Rational(1, 6) * q1v - n1v + 6 * r1v + 6 * h1v == 0
assert n1v**2 == h1v * q1v
assert -n1v * q1v + 6 * h1v * r1v == -6

# Quotient countercontrol at a simple T-root outside D.
hs = [0, 1, 0, 0, 0, 0]
ns = [0, 1, 0, 1, 0, 0]
qs = [0, 1, 0, 2, 0, 0]
for k in range(1, 6):
    lhs = sum(ns[i] * ns[k - i] for i in range(k + 1))
    rhs = sum(hs[i] * qs[k - i] for i in range(k + 1))
    assert lhs == rhs
lhs6 = sum(ns[i] * ns[6 - i] for i in range(1, 6))
rhs6 = sum(hs[i] * qs[6 - i] for i in range(1, 6)) + 1
assert lhs6 == rhs6 == 1
assert -ns[1] * qs[1] == -1

print("beta5 a=18 scalar Bezout identity: exact replay passed")
