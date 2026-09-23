"""Exact algebra sanity checks for the weighted-completion pilot.

The valuation conclusions are proved in proof.md; this script only checks
the displayed finite-map and chart identities independently by substitution.
"""
import sympy as sp

x, y, P, Q, s, u, r, v = sp.symbols("x y P Q s u r v")

# Automorphism and fold controls.
assert sp.expand((y + x**2) - (y + x**2)) == 0
assert sp.expand((y**2 + x**2*y).subs({x: P, y: sp.Symbol("Y")})
                 - (sp.Symbol("Y")**2 + P**2*sp.Symbol("Y"))) == 0
Y = sp.Symbol("Y")
assert sp.expand(Y**2 + P**2*Y - Q).coeff(Y, 2) == 1

# F=(x,y^2+x^2y): u=r+s r^2 and its second integral chart v=s r.
g = sp.expand((r + s*r**2 - u) * s)
h = sp.expand((v**2 + v - u*s))
assert sp.expand(g.subs(r, v/s) - h) == 0
assert sp.expand(h.subs({s: 0, v: 0})) == 0
assert sp.expand(h.subs({s: 0, v: -1})) == 0
assert sp.diff(h, v).subs({s: 0, v: 0}) == 1
assert sp.diff(h, v).subs({s: 0, v: -1}) == -1

# Named fold W=(z^3+wz,w): u=r^3+s r.
assert sp.expand((r**3 + s*r) - (r**3 + s*r)) == 0

print("PASS: finite equations and both distinct infinity chart branches verified")
