#!/usr/bin/env python3
"""Exact behavioral checks for the polynomial polar realization control."""
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


X, Y, s, y, t, z, g, h = sp.symbols("X Y s y t z g h")
checks = []


def zero(label, expr):
    value = sp.cancel(sp.expand(expr))
    assert value == 0, (label, value)
    checks.append(label)


def jacobian(f, k, a, b):
    return sp.expand(sp.diff(f, a) * sp.diff(k, b)
                     - sp.diff(f, b) * sp.diff(k, a))


def polar_remainder(expr, polar):
    return sp.rem(sp.Poly(expr, X, domain=sp.QQ.poly_ring(Y)),
                  sp.Poly(polar, X, domain=sp.QQ.poly_ring(Y))).as_expr()


G = (X - Y**2) + (X - Y**2)**2 * Y
H = Y - X*Y**2 + sp.Rational(5, 2)*Y**4
GX, GY = sp.diff(G, X), sp.diff(G, Y)
HX, HY = sp.diff(H, X), sp.diff(H, Y)
J = jacobian(G, H, X, Y)
zero("whole-plane Bezout identity", GX*HY + 4*Y**2*GY - 1)
zero("Jacobian defect retains its polar factor", J - 1 + 3*Y**2*GY)
zero("actual polynomial derivatives commute", sp.diff(HX, Y)-sp.diff(HY, X))
zero("full polar quotient", polar_remainder(J-1, GY))
assert J.subs({X: 0, Y: 0}) == 1
assert J.subs({X: 0, Y: 1}) == -8
checks.append("independent point values exclude a constant Jacobian")

# Test an actual retained zero independently of the divisor identity.
critical_X = 3 + sp.sqrt(57)/3
zero("retained critical point", J.subs({X: critical_X, Y: 1}))
assert sp.simplify(GY.subs({X: critical_X, Y: 1})) != 0
checks.append("retained critical point is off the entire polar curve")

old_G = s + s**2*y
old_H = y - s*y**2 + sp.Rational(3, 2)*y**4
zero("polynomial source transport for G", G.subs({X: s+y**2, Y: y})-old_G)
zero("polynomial source transport for H", H.subs({X: s+y**2, Y: y})-old_H)
zero("inverse source transport", (X-Y**2).subs({X: s+y**2, Y: y})-s)

# Check the NEW target's integral equation by substitution into the old source.
A = y + sp.Rational(3, 2)*y**4 - h
F = sp.expand(A**2 + y*A - g*y**3)
zero("new target monic integral certificate", F.subs({g: old_G, h: old_H}))
assert sp.degree(F, y) == 8
assert sp.Poly(F, y).LC() == sp.Rational(9, 4)
zero("generic irreducibility coprimality datum", F.subs(y, 0)-h**2)
checks.append("degree eight and constant leading coefficient")

# Reconstruct the full chart from its defining surface equation.
boundary_y = t**2*z-t
boundary_X = 1/t + boundary_y**2
boundary_H = sp.cancel(H.subs({X: boundary_X, Y: boundary_y}))
boundary_J = sp.cancel(J.subs({X: boundary_X, Y: boundary_y}))
zero("surface equation on the second chart", boundary_y+t-z*t**2)
zero("varying output on the missing chart", G.subs({X: boundary_X, Y: boundary_y})-z)
zero("boundary mate transport", boundary_H - (
    -2*t+3*t**2*z-t**3*z**2+sp.Rational(3, 2)*t**4*(1-t*z)**4))
assert sp.denom(boundary_H) == 1
assert boundary_H.subs(t, 0) == 0
assert sp.diff(boundary_H, t).subs(t, 0) == -2
assert boundary_J.subs(t, 0) == -2
zero("source volume on the missing chart", jacobian(boundary_X, boundary_y, t, z)+1)
zero("target and source chart chain rule", jacobian(z, boundary_H, t, z)+boundary_J)
checks.append("missing prime has index one and nonzero boundary Jacobian")

# Positive controls have independently supplied polynomial inverses.
for m, k in [(2, 2), (3, 2), (2, 3)]:
    P = X+Y**m
    Q = Y+P**k
    r, w = sp.symbols("r w")
    inverse_Y = w-r**k
    inverse_X = r-inverse_Y**m
    zero(f"automorphism {m},{k} Jacobian", jacobian(P, Q, X, Y)-1)
    zero(f"automorphism {m},{k} left X", inverse_X.subs({r: P, w: Q})-X)
    zero(f"automorphism {m},{k} left Y", inverse_Y.subs({r: P, w: Q})-Y)
    inverse_sub = {X: inverse_X, Y: inverse_Y}
    zero(f"automorphism {m},{k} right P", P.subs(inverse_sub, simultaneous=True)-r)
    zero(f"automorphism {m},{k} right Q", Q.subs(inverse_sub, simultaneous=True)-w)

# Negative and mutated controls prevent an identity-only checker from passing.
assert polar_remainder(jacobian(G, Y, X, Y)-1, GY) != 0
mutant = H-Y**4
assert polar_remainder(jacobian(G, mutant, X, Y)-1, GY) != 0
checks.append("old mate and deliberately mutated primitive fail the polar identity")

report = {
    "status": "PASS",
    "coefficient_field": "Q (one exact algebraic point in Q(sqrt(57)))",
    "variable_order": "X over Q[Y] for polar division; y over Q[g,h] for integrality",
    "scope": "exact certificates and controls; universal proofs require reconstruction",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": checks,
}
print(json.dumps(report, indent=2))
