#!/usr/bin/env python3
"""Exact bounded replay of the beta5,s14 top-two and corrected j=2 rows.

This is symbolic replay of the displayed coefficient identities. It does not
verify the geometric hypotheses of the higher-band theorem and is not a JC2
certificate.
"""

from __future__ import annotations

import json

import sympy as sp


z, t = sp.symbols("z t")
g, sdeg = 20, 14
m = 2 * sdeg - g
M = 3 * sdeg - g - 1


def fn(name: str):
    return sp.Function(name)(z)


def bracket(left, right):
    return sp.diff(left, z) * sp.diff(right, t) - sp.diff(left, t) * sp.diff(right, z)


def coeff(poly, degree: int):
    return sp.Poly(sp.expand(poly), t).coeff_monomial(t**degree)


# Only these H coefficients can enter the three displayed top rows.
h = {a: fn(f"h{a}") for a in range(2, g)}
H = t**g + sum(h[a] * t ** (g - a) for a in h)
u, n1, n2 = fn("u"), fn("n1"), fn("n2")
N = u * t**sdeg + n1 * t ** (sdeg - 1) + n2 * t ** (sdeg - 2)

# The top three quotient coefficients, using that H is monic and depressed.
q0 = u**2
q1 = 2 * u * n1
q2 = n1**2 + 2 * u * n2 - h[2] * u**2
Qtop = q0 * t**m + q1 * t ** (m - 1) + q2 * t ** (m - 2)

c5, c10, c15 = sp.symbols("c5 c10 c15")
r2, r1, r0 = fn("r2"), fn("r1"), fn("r0")
R = c5 * t**5 + c10 * t**10 + c15 * t**15 + r2 * t**2 + r1 * t + r0

C0 = u**3
C1 = 3 * u**2 * n1
C2 = 3 * u**2 * n2 + 3 * u * n1**2
L = 5 * c5 * h[3] + 10 * c10 * h[8] + 15 * c15 * h[13]
T = 5 * c5 * h[5] + 10 * c10 * h[10] + 15 * c15 * h[15]
F0 = sp.Rational(g, 3) * C0 + 2 * L - 2 * g * r2
F1 = sp.Rational(g, 3) * C1 + 2 * (5 * c5 * h[4] + 10 * c10 * h[9] + 15 * c15 * h[14]) - 2 * g * r1
F2 = sp.Rational(g, 3) * C2 + 2 * T - 2 * g * r0

rows = []
for j, F in enumerate((F0, F1, F2)):
    E = coeff(bracket(N, Qtop) - 2 * bracket(H, R), M - j)
    rows.append(sp.simplify(E + sp.diff(F, z)))

assert rows[0] == 0
assert rows[1] == 0

raw_j2 = (
    22 * h[2] * u**2 * sp.diff(u, z)
    + 14 * u**3 * sp.diff(h[2], z)
    - 4 * r2 * sp.diff(h[2], z)
    + 36 * h[2] * sp.diff(r2, z)
)
assert sp.simplify(rows[2] - raw_j2) == 0

forced_r2 = u**3 / 6 + L / 20
reduced_j2 = (
    sp.Rational(40, 3) * sp.diff(u**3 * h[2], z)
    + sp.Rational(9, 5) * h[2] * sp.diff(L, z)
    - sp.Rational(1, 5) * L * sp.diff(h[2], z)
)
assert sp.simplify(rows[2].subs(r2, forced_r2) - reduced_j2) == 0

print(json.dumps({
    "status": "PASS",
    "checks": 4,
    "tuple": [4, 5, 8, 12],
    "s": 14,
    "top_rows_j0_j1": "exact_derivative",
    "forced_r2": "u^3/6 + (5*c5*h3+10*c10*h8+15*c15*h13)/20",
    "j2_integrated": False,
    "j2_residual_after_r2": "(40/3)*(u^3*h2)' + (9/5)*h2*L' - (1/5)*L*h2'",
    "scope": "bounded symbolic replay; theorem hypotheses and closure remain open",
}, indent=2, sort_keys=True))
