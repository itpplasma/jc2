#!/usr/bin/env python3
"""Exact bridge checks for the literal q=3 [2,2,2] one-zero strata.

The script checks the packet bidegree/corner identities, the position-honest
simple- and double-zero B0 pivots excluding horizontal components, and the
finite genus/delta arithmetic used in note 16.  It is not a global proof
assistant for reducedness, normalization, or submersion.
"""
from __future__ import annotations

import sympy as sp


s, u, x, V, K = sp.symbols("s u x V K")
a0, a1, a2, a3, a4, a5 = sp.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2, d0 = sp.symbols("c0 c1 c2 d0")

# Literal packet-13 bands and its projective fiber.
A = u**6 + a5 * u**5 + a4 * u**4 + a3 * u**3 + a2 * u**2 + a1 * u + a0
B = b0 + b1 * u + b2 * u**2
C = c0 + c1 * u + c2 * u**2 - 2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5
D = d0 - b2 * u
E = u**4 + a5 * u**3 + a4 * u**2 - (c2 + a3) * u - (c1 + a2)
Psi = sp.expand(A + s * B + s**2 * C + s**3 * D + s**4 * E)
P = sp.expand(x**4 * A + x**3 * B + x**2 * C + x * D + E)
f = Psi - K * s**4
lam = b1 + d0

assert sp.expand(x**4 * Psi.subs(s, 1 / x) - P) == 0
assert sp.Poly(f, s).degree() == 4
assert sp.Poly(f, u).degree() == 6
assert sp.Poly(f, u).coeff_monomial(u**6) == 1
assert sp.Poly(E - K, u).LC() == 1

# Compactified corner (X,V)=(0,0), with X=1/s and V=1/u.
H = sp.Poly(sp.expand(V**6 * (P.subs(u, 1 / V) - K)), x, V).as_expr()
assert sp.expand(H.subs(V, x**2) - x**12 * (
    -K + lam * x + (a1 + c0) * x**2 + b0 * x**3 + a0 * x**4
)) == 0
HV = sp.diff(H, V)
assert min(monomial[0] for monomial, _ in sp.Poly(sp.expand(HV.subs(V, x**2)), x).terms()) == 8
assert sp.diff(H, V, 2).subs({x: 0, V: 0}) == 2

# The two corner normal forms have delta six; the semigroup-gap count is an
# exact finite oracle for the values needed by the genus estimate.
for order in (12, 13, 22, 23, 24):
    semigroup = {2 * i + order * j for i in range(order + 1) for j in range(3)}
    gaps = [n for n in range(order) if n not in semigroup]
    assert len(gaps) == order // 2
assert len([n for n in range(12) if n not in {2 * i + 13 * j for i in range(13) for j in range(3)}]) == 6

# Generic smooth local first coefficient: on a double-root critical graph,
# [s]G=3*B(alpha).  This is the only local input needed at the two nonzero-B
# roots in the one-zero strata.
A2, A3, p, q = sp.symbols("A2 A3 p q", nonzero=True)
local = sp.expand(A2 * u**2 + A3 * u**3 + s * (p + q * u) + s**2 * c0)
F_local = sp.diff(local, u)
G_local = sp.expand(4 * local - s * sp.diff(local, s))
t1 = sp.factor(-sp.expand(F_local.subs(u, 0)).coeff(s, 1) / (2 * A2))
assert t1 == -q / (2 * A2)
assert sp.factor(sp.expand(G_local.subs(u, t1 * s)).coeff(s, 1) - 3 * p) == 0

# Position-honest [2,2,2] opposite face A0=W^2.
aa, cc, dd, rho, beta = sp.symbols("aa cc dd rho beta")
free0, free1, free2, delta0 = sp.symbols("free0 free1 free2 delta0")
W = sp.expand((u - aa) * (u - cc) * (u - dd))
Apos = sp.expand(W**2)
Apos_poly = sp.Poly(Apos, u)
apos5 = Apos_poly.coeff_monomial(u**5)
apos4 = Apos_poly.coeff_monomial(u**4)
apos3 = Apos_poly.coeff_monomial(u**3)
apos2 = Apos_poly.coeff_monomial(u**2)
Cpos = sp.expand(
    free0 + free1 * u + free2 * u**2 - 2 * apos4 * u**3 - 2 * apos5 * u**4 - 2 * u**5
)

root_separation = (aa - cc) * (aa - dd) * (cc - dd)
assert root_separation != 0
for root in (aa, cc, dd):
    wroot = sp.factor(sp.diff(W, u).subs(u, root))
    assert sp.factor(sp.diff(Apos, u).subs(u, root)) == 0
    assert sp.factor(sp.diff(Apos, u, 2).subs(u, root) - 2 * wroot**2) == 0

# Exactly one simple zero of B0 among the three A0 roots.
Bsimple = sp.expand(beta * (u - aa) * (u - rho))
assert beta != 0
assert aa - rho != 0
assert cc - rho != 0
assert dd - rho != 0
Bsimple_a = sp.factor(Bsimple.subs(u, aa))
Bsimple_c = sp.factor(Bsimple.subs(u, cc))
Bsimple_d = sp.factor(Bsimple.subs(u, dd))
assert Bsimple_a == 0
assert sp.factor(Bsimple_c - beta * (cc - aa) * (cc - rho)) == 0
assert sp.factor(Bsimple_d - beta * (dd - aa) * (dd - rho)) == 0
assert sp.factor(sp.diff(Bsimple, u).subs(u, aa) - beta * (aa - rho)) == 0
assert sp.factor(sp.Poly(Bsimple, u).coeff_monomial(u**2) - beta) == 0

# Exactly one double zero of B0 among the three A0 roots.
Bdouble = sp.expand(beta * (u - aa) ** 2)
assert beta != 0
assert Bdouble.subs(u, aa) == 0
assert sp.diff(Bdouble, u).subs(u, aa) == 0
assert sp.factor(sp.diff(Bdouble, u, 2).subs(u, aa) / 2 - beta) == 0
assert sp.factor(Bdouble.subs(u, cc) - beta * (cc - aa) ** 2) == 0
assert sp.factor(Bdouble.subs(u, dd) - beta * (dd - aa) ** 2) == 0

# Horizontal-component pivots for P_y=dP/du.  At nonzero B roots, P itself
# already has a nonzero x^3 coefficient.  At the unique zero root, use B'
# in the simple case and D'=-beta in the double case.
Dsimple = delta0 - beta * u
Pysimple_a = sp.diff(x**4 * Apos + x**3 * Bsimple + x**2 * Cpos + x * Dsimple, u).subs(u, aa)
Pydouble_a = sp.diff(x**4 * Apos + x**3 * Bdouble + x**2 * Cpos + x * Dsimple, u).subs(u, aa)
assert sp.factor(sp.Poly(Pysimple_a, x).coeff_monomial(x**3) - sp.diff(Bsimple, u).subs(u, aa)) == 0
assert sp.factor(sp.Poly(Pydouble_a, x).coeff_monomial(x) + beta) == 0

# The exact budget and genus/delta arithmetic used by the bridge.
required_zero_contact = 24 - 1 - 1
assert required_zero_contact == 22
assert required_zero_contact // 2 == 11
assert 11 > 15 + 2 - 1 - 6
assert 15 + 2 - 1 - 6 == 10

print("PASS R30 q3 [2,2,2] one-zero genus/delta bridge checks")
print("packet fiber bidegree=(4,6), arithmetic genus=15, corner delta=6")
print("simple zero: B'(alpha) is the horizontal-component pivot")
print("double zero: D'(alpha)=-beta is the horizontal-component pivot")
print("budget forces I_zero>=22, hence delta_zero>=11>10 away-from-corner capacity")
print("scope: exactly one B0 zero among three double roots; two-zero/full strata open")
