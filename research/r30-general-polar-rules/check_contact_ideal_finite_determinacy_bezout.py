#!/usr/bin/env python3
"""Exact controls for the simple-branch Bézout contact bound."""
from __future__ import annotations

import sympy as sp


s, v = sp.symbols("s v")


def euler_pair(psi: sp.Expr, M: int) -> tuple[sp.Expr, sp.Expr]:
    return sp.expand(sp.diff(psi, v)), sp.expand(M * psi - s * sp.diff(psi, s))


def order_at_zero(expr: sp.Expr) -> int | None:
    p = sp.Poly(sp.expand(expr), s)
    if p.is_zero:
        return None
    return min(mon[0] for mon, coeff in p.terms() if coeff != 0)


def branch_data(psi: sp.Expr, M: int, branch: sp.Expr, c: sp.Expr) -> None:
    F, G = euler_pair(psi, M)
    phi = sp.expand(psi.subs(v, branch))
    g = sp.expand(G.subs(v, branch))
    H = sp.expand(psi - c * s**M)
    h_branch = sp.expand(H.subs(v, branch))
    d = sp.Poly(psi, s, v).total_degree()
    B = (d - 1) * max(d, M)
    assert sp.expand(g - (M * phi - s * sp.diff(phi, s))) == 0
    assert sp.diff(F, v).subs({s: 0, v: branch.subs(s, 0)}) != 0
    assert order_at_zero(h_branch) is not None
    assert order_at_zero(h_branch) == order_at_zero(phi - c * s**M)
    assert order_at_zero(h_branch) <= B
    assert sp.gcd(sp.Poly(F, s, v), sp.Poly(H, s, v)).as_expr() == 1
    assert sp.degree(F, v) <= d - 1
    assert sp.Poly(H, s, v).total_degree() <= max(d, M)
    return B, order_at_zero(g), order_at_zero(h_branch)


# The post-resonance falsifier remains below the new degree bound.
c = sp.symbols("c")
psi = v**2 + s**4 * (1 + c * v)
branch = -c * s**4 / 2
B, g_order, h_order = branch_data(psi.subs(c, 1), 4, branch.subs(c, 1), 1)
assert (B, g_order, h_order) == (20, 8, 8)

# A second simple branch gives a nonzero finite contact below the bound.
psi2 = v**2 + s**2 * v + s**3
branch2 = -s**2 / 2
B2, g_order2, h_order2 = branch_data(psi2, 3, branch2, 1)
assert (B2, g_order2, h_order2) == (6, 4, 4)

# Identically resonant contact forces the explicit common component.
psi3 = v**2 + s**4
F3, G3 = euler_pair(psi3, 4)
branch3 = sp.Integer(0)
phi3 = sp.expand(psi3.subs(v, branch3))
assert sp.expand(G3.subs(v, branch3)) == 0
assert sp.expand(phi3 - s**4) == 0
H3 = sp.expand(psi3 - s**4)
assert sp.gcd(sp.Poly(F3, s, v), sp.Poly(H3, s, v)).as_expr() == v

# Euler coefficient identity on an arbitrary polynomial branch shadow.
coeffs = sp.symbols("a0:8")
formal_phi = sum(coeffs[n] * s**n for n in range(8))
formal_g = sp.expand(4 * formal_phi - s * sp.diff(formal_phi, s))
for n in range(8):
    assert formal_g.coeff(s, n) == (4 - n) * coeffs[n]

print("PASS simple-branch Bezout contact finite-determinacy controls")
print(f"post-resonance example: B={B}, ord(g)={g_order}, ord(H)={h_order}")
print(f"second example: B={B2}, ord(g)={g_order2}, ord(H)={h_order2}")
print("identically resonant example: gcd(F,H) = v")
print("scope: degree-dependent simple-branch theorem; projective/source adapters remain open")
