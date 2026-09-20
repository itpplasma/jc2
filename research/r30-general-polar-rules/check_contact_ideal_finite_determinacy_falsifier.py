#!/usr/bin/env python3
"""Exact local falsifier for the R30 contact-ideal closure shortcut.

This is deliberately a bounded algebra check. It verifies the smooth
post-resonant example, a later-band example, and the m=3,4 failure of the
ordinary Hensel hypothesis. It does not assert a universal contact bound.
"""
from __future__ import annotations

import sympy as sp


s, v, c, a = sp.symbols("s v c a")
M = 4


def euler_pair(psi: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
    return sp.expand(sp.diff(psi, v)), sp.expand(M * psi - s * sp.diff(psi, s))


# Smooth support with a resonant band whose v-jet feeds a later coefficient.
psi = v**2 + s**4 * (1 + c * v)
F, G = euler_pair(psi)
assert F == 2 * v + c * s**4
assert G == 4 * v**2
branch = -c * s**4 / 2
assert sp.factor(G.subs(v, branch) - c**2 * s**8) == 0
for n in range(1, 8):
    assert sp.expand(G.subs(v, branch)).coeff(s, n) == 0
assert sp.expand(G.subs(v, branch)).coeff(s, 8) == c**2

F1 = sp.Poly(F.subs(c, 1), v, s)
G1 = sp.Poly(G.subs(c, 1), v, s)
assert F1.gcd(G1).as_expr() == 1
gb = sp.groebner([F.subs(c, 1), G.subs(c, 1)], v, s, order="lex")
gb_expr = [sp.factor(p.as_expr()) for p in gb.polys]
assert sp.factor(2 * v + s**4) in gb_expr
assert s**8 in gb_expr

# A later native band is visible only after the Euler row.
psi_late = v**2 + s**4 + a * s**5
F_late, G_late = euler_pair(psi_late)
assert F_late == 2 * v
assert G_late == 4 * v**2 - a * s**5
assert sp.factor(G_late.subs(v, 0) + a * s**5) == 0
late_gb = sp.groebner(
    [F_late.subs(a, 1), G_late.subs(a, 1)], v, s, order="lex"
)
assert [sp.factor(p.as_expr()) for p in late_gb.polys] == [v, s**5]

# For m>=3 the same legal source shape has no ordinary Hensel pivot.
for m in (3, 4):
    psi_m = v**m + s**4 * (1 + c * v)
    F_m, G_m = euler_pair(psi_m)
    assert F_m == m * v ** (m - 1) + c * s**4
    assert G_m == 4 * v**m
    assert sp.diff(F_m, v).subs({s: 0, v: 0, c: 1}) == 0
    assert (
        sp.Poly(F_m.subs(c, 1), v, s)
        .gcd(sp.Poly(G_m.subs(c, 1), v, s))
        .as_expr()
        == 1
    )

print("PASS contact-ideal post-resonance falsifier")
print("m=2: E1..E7=0, E8=c^2; at c=1 Groebner=(2v+s^4,s^8), gcd=1")
print("later band: E1..E4=0, E5=-a; at a=1 ideal=(v,s^5), gcd=1")
print("m=3,4: F_v(0,0)=0 and gcd(F,G)=1; split/Newton chart required")
print("scope: exact local falsifier, not a universal contact-capacity theorem")
