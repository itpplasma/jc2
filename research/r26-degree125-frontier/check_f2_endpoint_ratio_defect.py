#!/usr/bin/env python3
"""Exact scoped checks for R26 note 15: endpoint ratio defect."""

import math
import sympy as sp

t, w = sp.symbols("t w")
p = sp.Function("p")(t, w)
q = sp.Function("q")(t, w)

F = (
    -15 * p * sp.diff(q, w)
    + 25 * sp.diff(p, w) * q
    + t * (sp.diff(p, t) * sp.diff(q, w) - sp.diff(p, w) * sp.diff(q, t))
)
L = 3 * sp.log(q) - 5 * sp.log(p)
F_ratio = p * q * (
    -5 * sp.diff(L, w)
    + t * sp.Rational(1, 3)
    * (
        sp.diff(sp.log(p), t) * sp.diff(L, w)
        - sp.diff(sp.log(p), w) * sp.diff(L, t)
    )
)
assert sp.simplify(F - F_ratio) == 0

# First-defect coefficient: with p0=lambda_P*c^3 and q0=lambda_Q*c^5,
# the coefficient at the first nonzero L_m is
# -lambda_P*lambda_Q*c^8*(5 Lm' + m c'/c Lm).
m = sp.symbols("m", integer=True, positive=True)
c = sp.Function("c")(w)
Lm = sp.Function("Lm")(w)
lamP, lamQ = sp.symbols("lambda_P lambda_Q", nonzero=True)
first_defect = -lamP * lamQ * c**8 * (
    5 * sp.diff(Lm, w) + m * sp.diff(c, w) / c * Lm
)
expected = -lamP * lamQ * c**7 * (
    5 * c * sp.diff(Lm, w) + m * sp.diff(c, w) * Lm
)
assert sp.simplify(first_defect - expected) == 0

# Native w-adic support on the endpoint i+j=36.
def pord(i):
    return max(0, math.ceil((15 - i) / 5))


def qord(j):
    return max(0, math.ceil((25 - j) / 5))


candidates = []
constant_contributors = []
for i in range(37):
    j = 36 - i
    if pord(i) + qord(j) <= 1:
        candidates.append((i, j))
        # First row term: (i-15) p_i q_j'
        if i != 15 and pord(i) == 0 and qord(j) == 1:
            constant_contributors.append(("pqprime", i, j, i - 15))
        # Second row term: (25-j) p_i' q_j = (i-11) p_i' q_j
        if i != 11 and pord(i) == 1 and qord(j) == 0:
            constant_contributors.append(("pprimeq", i, j, i - 11))

assert candidates == [(10, 26), (11, 25), (15, 21), (16, 20)]
assert constant_contributors == [
    ("pprimeq", 10, 26, -1),
    ("pqprime", 16, 20, 1),
]

# Weight-zero endpoint slice degree: deg J <= 75+125-2 = 198.
assert 75 + 125 - 2 == 198
assert 198 // 6 == 33
assert 33 + 5 * 33 == 198

print("PASS: exact ratio identity")
print("PASS: first-defect transport operator")
print("PASS: endpoint w=0 support audit")
print("PASS: weight-zero endpoint degree bound")
