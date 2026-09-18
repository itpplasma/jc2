#!/usr/bin/env python3
"""Exact scoped replay of the [3,1,1,1] simple-root accounting.

This checker verifies the position-honest packet-13 identity
F(0,alpha)=A0'(alpha) at each simple root of the literal degree-six face.
The reviewed R29 triple-root bound I_a <= 14 is an explicit imported input;
this file checks the partition-level bridge and the strict budget comparison,
not the earlier local Hensel filters.
"""
from __future__ import annotations

import sympy as sp


u, s = sp.symbols("u s")
a, p, q, r = sp.symbols("a p q r")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2 = sp.symbols("c0 c1 c2")
d0 = sp.symbols("d0")

# Literal degree-six opposite face at its actual root positions.  No source
# translation is applied; v=u-alpha is only the local coordinate at a root.
A = sp.expand((u - a) ** 3 * (u - p) * (u - q) * (u - r))
A_poly = sp.Poly(A, u, domain=sp.QQ.frac_field(a, p, q, r))
a2 = A_poly.coeff_monomial(u**2)
a3 = A_poly.coeff_monomial(u**3)
a4 = A_poly.coeff_monomial(u**4)
a5 = A_poly.coeff_monomial(u**5)

# These are the literal packet-13 coefficient relations.  C and E use the
# three free low C coefficients, while D has the quadratic-B slope.
B = b0 + b1 * u + b2 * u**2
C = sp.expand(c0 + c1 * u + c2 * u**2 - 2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5)
D = d0 - b2 * u
E = sp.expand(u**4 + a5 * u**3 + a4 * u**2 - (c2 + a3) * u - (c1 + a2))
Psi = sp.expand(A + s * B + s**2 * C + s**3 * D + s**4 * E)
F = sp.diff(Psi, u)
G = sp.expand(4 * Psi - s * sp.diff(Psi, s))


def verify_simple_root(alpha: sp.Symbol, other_1: sp.Symbol, other_2: sp.Symbol) -> None:
    """Check the literal local unit identity at a simple root."""
    f0 = sp.factor(F.subs({s: 0, u: alpha}))
    g0 = sp.factor(G.subs({s: 0, u: alpha}))
    expected = (alpha - a) ** 3 * (alpha - other_1) * (alpha - other_2)
    assert sp.expand(f0 - expected) == 0
    assert sp.expand(g0) == 0
    # Pairwise distinctness is the exact legal hypothesis making this unit.
    assert expected != 0


verify_simple_root(p, q, r)
verify_simple_root(q, p, r)
verify_simple_root(r, p, q)

# The local bound is imported from the reviewed R29 bundle.  Keep the budget
# arithmetic explicit so a later change cannot silently weaken the bridge.
TRIPLE_ROOT_BOUND = 14
OPPOSITE_REQUIRED = 24
SIMPLE_ROOT_TOTAL = 0
assert TRIPLE_ROOT_BOUND + SIMPLE_ROOT_TOTAL < OPPOSITE_REQUIRED

print("PASS R29 [3,1,1,1] position-honest simple-root accounting")
print("F(0,alpha)=A0'(alpha) is a unit at p,q,r; contributions = (0,0,0)")
print("imported triple-root bound: I_a <= 14")
print("opposite budget: 24; maximum partition contribution: 14")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,1,1,1] only")
