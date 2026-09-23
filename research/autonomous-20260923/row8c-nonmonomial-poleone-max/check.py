#!/usr/bin/env python3
"""Exact behavioral oracles for the first-free leading-integral theorem."""

import sympy as sp

x, y, t, B, s, w, z = sp.symbols("x y t B s w z")


def equal(actual, expected, label):
    assert sp.cancel(actual - expected) == 0, label


def jac(P, Q, a, b):
    return sp.diff(P, a) * sp.diff(Q, b) - sp.diff(P, b) * sp.diff(Q, a)


def ode(a, r, R):
    return sp.cancel(sp.diff(R, B) + sp.diff(a, B) * R / (r * a) - 1 / B)


# Independent source-chart differentiation for several m; the proof is symbolic.
for m in (2, 3, 7):
    equal(jac(B / t**m, t ** (m + 1) / B, t, B), -1 / B, "chart form")

# A genuine Keller automorphism supplies a positive semantic oracle.
P_auto, Q_auto = x + y**2, y
equal(jac(P_auto, Q_auto, x, y), 1, "actual automorphism")
equal(ode(B, 2, sp.Integer(2)), 0, "automorphism leading primitive")

# The forbidden leading face has an independent nonzero-residue certificate.
# u^2=B(B-1), B=1/(1-z^2), u=z/(1-z^2).
B_bad = 1 / (1 - z**2)
u_bad = z / (1 - z**2)
bad_differential = sp.cancel(u_bad / B_bad * sp.diff(B_bad, z))
equal(bad_differential, 2 * z**2 / (1 - z**2) ** 2, "bad pullback")
bad_residue = sp.residue(bad_differential, z, 1)
assert bad_residue != 0, "an exact rational differential has zero residues"

# Surviving primitive: B=z^3+1 and u=B*z^2, computed on the cover.
B_good, u_good = z**3 + 1, (z**3 + 1) * z**2
equal(u_good / B_good * sp.diff(B_good, z), sp.diff(sp.Rational(3, 5) * z**5, z), "good cover primitive")
R = sp.Rational(3, 5) * (B - 1) / B
equal(ode(B**6 * (B - 1) ** 4, 6, R), 0, "P leading ODE")
equal(ode(B**9 * (B - 1) ** 6, 9, R), 0, "Q leading ODE")
assert ode(B**6 * (B - 1) ** 4, 6, R + 1 / B) != 0, "mutated primitive"

# The surviving control is constructed in the original polynomial ring.
B_xy = x**3 * y**2
W_xy = x**2 * y
G = x * (1 - B_xy)
H = W_xy**3 * (B_xy - 1) ** 2
S = G + H
P, Q = S**2 - y, S**3 + S - sp.Rational(3, 2) * x * y
J = jac(P, Q, x, y)
equal(J.subs(y, 0), 1, "whole y=0 line")
equal(J.subs(x, 0), 1 - sp.Rational(3, 2) * y, "global Keller failure")

S_D = sp.cancel(S.subs({x: B / t**2, y: t**3 / B}, simultaneous=True))
equal(S_D, B**3 * (B - 1) ** 2 / t**3 + B * (1 - B) / t**2, "original D0 chart")
P_D = S_D**2 - t**3 / B
Q_D = S_D**3 + S_D - sp.Rational(3, 2) * t
equal(sp.limit(t**6 * P_D, t, 0), B**6 * (B - 1) ** 4, "P D0 face")
equal(sp.limit(t**9 * Q_D, t, 0), B**9 * (B - 1) ** 6, "Q D0 face")

S_E = sp.cancel(S_D.subs(B, 1 + t * s))
equal(S_E, (-(1 + t * s) * s + (1 + t * s) ** 3 * s**2) / t, "E chart")
equal(sp.limit(t * S_E, t, 0), s * (s - 1), "E principal coefficient")
S_M = sp.cancel(S_E.subs(s, t * w))
equal(S_M, -(1 + t**2 * w) * w + (1 + t**2 * w) ** 3 * t * w**2, "same M chart")
P_M = S_M**2 - t**3 / (1 + t**2 * w)
Q_M = S_M**3 + S_M - sp.Rational(3, 2) * t
equal(P_M.subs(t, 0), w**2, "M P restriction")
equal(Q_M.subs(t, 0), -w**3 - w, "M Q restriction")

# Independent chart Jacobian agrees with the original polynomial Jacobian.
# Keep the rational functions factored to avoid an unnecessary large expansion.
source_chart_J = jac(B / t**2, t**3 / B, t, B)
J_from_chart = sp.cancel(jac(P_D, Q_D, t, B) / source_chart_J)
J_original_chart = J.subs({x: B / t**2, y: t**3 / B}, simultaneous=True)
equal(J_from_chart, J_original_chart, "chain-rule behavioral oracle")

print(f"PASS: exact source, primitive, residue, mutation and first-free controls; forbidden residue={bad_residue}")
