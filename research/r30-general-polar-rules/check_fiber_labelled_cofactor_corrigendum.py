#!/usr/bin/env python3
"""Exact audit of the position-honest cofactor correction for R30 note 44."""
from __future__ import annotations

import sympy as sp


u, a, S, Pi, b = sp.symbols("u a S Pi b")
R = 1 - S + Pi
q_corr = (u - a) ** 2 - S * (u - a) + Pi
q_print = u ** 2 - S * (u - a) + Pi

assert sp.expand(q_corr.subs(u, a) - Pi) == 0
assert sp.expand(q_corr.subs(u, a + 1) - R) == 0
assert sp.expand(q_print.subs(u, a) - (a ** 2 + Pi)) == 0
assert sp.expand(q_print.subs(u, a + 1) - (a ** 2 + 2 * a + R)) == 0
assert sp.factor(q_print - q_corr - (2 * a * u - a ** 2)) == 0

# The position-honest native factor is distinct at a legal nonzero-a witness.
witness = {a: 2, S: 3, Pi: 5, u: sp.Rational(7, 3)}
assert q_print.subs(witness) != q_corr.subs(witness)

t = u - a
A0 = t ** 2 * (t - 1) ** 2 * q_corr
B0 = b * t * (t - 1)
assert sp.expand(A0 - t ** 2 * (t - 1) ** 2 * q_corr) == 0
assert sp.factor(B0.subs(u, a)) == 0
assert sp.factor(B0.subs(u, a + 1)) == 0

# Recompute the displayed native interpolation determinant symbolically.
M = sp.Matrix([
    [1, a, a ** 2, 0],
    [0, b / (2 * Pi), a * b / Pi, 1],
    [1, a + 1, (a + 1) ** 2, 0],
    [0, -b / (2 * R), -b * (a + 1) / R, 1],
])
assert sp.factor(M.det() - b * (1 - S) / (2 * Pi * R)) == 0

print("PASS R30 position-honest cofactor corrigendum")
print("corrected values: q(a)=Pi, q(a+1)=R=1-S+Pi")
print("printed cofactor differs by 2*a*u-a^2 for nonzero a")
print("native J2/J3 determinant: b*(1-S)/(2*Pi*R)")
print("scope: source spelling and matrix consistency only; no new closure")
