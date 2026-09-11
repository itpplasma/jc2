#!/usr/bin/env python3
"""Exact bounded replay of the beta=7,s=15 j=2/j=4 higher-band rows.

This checks the next live slice after the beta5,s14 replay. It is symbolic
regression evidence only: it does not verify the geometric hypotheses or
close the higher-band branch.
"""

from __future__ import annotations

import json

import sympy as sp


z, t = sp.symbols("z t")
g, sdeg, h = 21, 15, 3
M = 3 * sdeg - g - 1


def fn(name: str):
    return sp.Function(name)(z)


def bracket(left, right):
    return sp.diff(left, z) * sp.diff(right, t) - sp.diff(left, t) * sp.diff(right, z)


def coeff(poly, degree: int):
    return sp.Poly(sp.expand(poly), t).coeff_monomial(t**degree)


H = t**g + sum(fn(f"h{a}") * t ** (g - a) for a in range(2, g))
ns = [fn(f"n{i}") for i in range(5)]
N = sum(ns[i] * t ** (sdeg - i) for i in range(5))

# The first five quotient coefficients suffice for rows j=0,1,2,4.
q = []
for j in range(5):
    n_squared = sum(ns[a] * ns[j - a] for a in range(j + 1))
    hq = sum(fn(f"h{a}") * q[j - a] for a in range(2, j + 1))
    q.append(sp.expand(n_squared - hq))
Q = sum(q[j] * t ** (2 * sdeg - g - j) for j in range(5))

c7, c14 = sp.symbols("c7 c14")
r3, r2, r1, r0 = [fn(f"r{i}") for i in [3, 2, 1, 0]]
R = c7 * t**7 + c14 * t**14 + r3 * t**3 + r2 * t**2 + r1 * t + r0

C0 = ns[0] ** 3
C1 = 3 * ns[0] ** 2 * ns[1]
F0 = sp.Rational(g, 3) * C0 + 2 * (7 * c7 * fn("h4") + 14 * c14 * fn("h11")) - 2 * g * r3
F1 = sp.Rational(g, 3) * C1 + 2 * (7 * c7 * fn("h5") + 14 * c14 * fn("h12")) - 2 * g * r2

bracket_expr = bracket(N, Q) - 2 * bracket(H, R)
actual = {j: coeff(bracket_expr, M - j) for j in [0, 1, 2, 4]}

# The first two rows are exact derivatives, and source character kills their
# integration constants in this tuple.
assert sp.simplify(actual[0] + sp.diff(F0, z)) == 0
assert sp.simplify(actual[1] + sp.diff(F1, z)) == 0

forced = {
    r3: (sp.Rational(g, 3) * C0 + 2 * (7 * c7 * fn("h4") + 14 * c14 * fn("h11"))) / (2 * g),
    r2: (sp.Rational(g, 3) * C1 + 2 * (7 * c7 * fn("h5") + 14 * c14 * fn("h12"))) / (2 * g),
}
E2 = sp.expand(actual[2].subs(forced))
E4 = sp.expand(actual[4].subs(forced))

# Both rows contain r1' with known coefficients. Their combination cancels
# r1' without division, but r1 itself survives through H_z R_t; this is the
# exact obstruction to an immediate closure in the next slice.
combination = sp.expand(E4 - sp.Rational(19, 21) * fn("h2") * E2)
assert sp.simplify(E2.coeff(sp.diff(r1, z))) == 42
assert sp.simplify(E4.coeff(sp.diff(r1, z))) == 38 * fn("h2")
assert not combination.has(sp.diff(r1, z))
assert sp.simplify(combination.coeff(r1)) == -2 * sp.diff(fn("h2"), z)

print(json.dumps({
    "status": "PASS",
    "checks": 6,
    "tuple": [5, 7, 6, 9],
    "s": 15,
    "top_rows_j0_j1": "exact_derivative",
    "forced_r3": "u^3/6 + (7*c7*h4+14*c14*h11)/21",
    "forced_r2": "u^2*n1/2 + (7*c7*h5+14*c14*h12)/21",
    "j2_integrated": False,
    "j2_r1prime_coefficient": "42",
    "j4_r1prime_coefficient": "38*h2",
    "r1prime_eliminated_without_division": True,
    "r1_surviving_combination_term": "-2*r1*h2'",
    "eliminated_relation_terms": len(combination.as_ordered_terms()),
    "scope": "bounded symbolic replay; beta7 s15 closure remains open",
}, indent=2, sort_keys=True))
