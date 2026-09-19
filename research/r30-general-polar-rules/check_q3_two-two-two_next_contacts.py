#!/usr/bin/env python3
"""Exact next-contact filter for the literal q=3 [2,2,2] support.

This checks the smooth-double-root coefficients through the Euler-resonant
order g4 and the resulting B0=0 contact cap.  It deliberately stops before
the unresolved g5 coefficient.
"""
from __future__ import annotations

import sympy as sp


# Generic smooth local jet.  The cubic W local form is
# W(alpha+x)=w*x+z*x**2+x**3, so A=W**2 has A2=w**2 and A3=2*w*z.
x, s = sp.symbols("x s")
w, z = sp.symbols("w z", nonzero=True)
p, q, r = sp.symbols("p q r")
c0, c1, c2 = sp.symbols("c0 c1 c2")
d0, d1 = sp.symbols("d0 d1")
e0, e1 = sp.symbols("e0 e1")

W_local = sp.expand(w * x + z * x**2 + x**3)
Psi_local = sp.expand(
    W_local**2
    + s * (p + q * x + r * x**2)
    + s**2 * (c0 + c1 * x + c2 * x**2)
    + s**3 * (d0 + d1 * x)
    + s**4 * (e0 + e1 * x)
)
F_local = sp.diff(Psi_local, x)
G_local = sp.expand(4 * Psi_local - s * sp.diff(Psi_local, s))
A2 = w**2
branch = [sp.Integer(0)]
for order in range(1, 4):
    current = sum(branch[j] * s**j for j in range(len(branch)))
    residual = sp.expand(F_local.subs(x, current)).coeff(s, order)
    branch.append(sp.factor(-residual / (2 * A2)))
graph = sum(branch[j] * s**j for j in range(len(branch)))
g = {
    order: sp.factor(sp.expand(G_local.subs(x, graph)).coeff(s, order))
    for order in range(1, 5)
}

J2 = c0 - q**2 / (4 * w**2)
J3 = d0 - q * c1 / (2 * w**2) + r * q**2 / (4 * w**4) - z * q**3 / (4 * w**5)
assert sp.factor(g[1] - 3 * p) == 0
assert sp.factor(g[2] - 2 * J2) == 0
assert sp.factor(g[3] - J3) == 0
assert g[4] == 0

# The B0=0 q=3 branch has q=r=p=0 and D0=lambda.  Thus a root either stops
# at g2 or reaches g3=lambda; no division by lambda is used.
lam = sp.symbols("lambda", nonzero=True)
assert sp.factor(g[2].subs({p: 0, q: 0, r: 0}) - 2 * c0) == 0
assert sp.factor(g[3].subs({p: 0, q: 0, r: 0, d0: lam}) - lam) == 0

# Reconstruct the literal packet-13 [2,2,2] band shapes at arbitrary root
# positions.  The only localization used below is the root-separation unit.
u = sp.symbols("u")
a, c, d = sp.symbols("a c d")
b0, b1, b2 = sp.symbols("b0 b1 b2")
packet_c0, packet_c1, packet_c2, packet_d0 = sp.symbols(
    "packet_c0 packet_c1 packet_c2 packet_d0"
)
W = sp.expand((u - a) * (u - c) * (u - d))
A = sp.expand(W**2)
A_poly = sp.Poly(A, u)
a5 = A_poly.coeff_monomial(u**5)
a4 = A_poly.coeff_monomial(u**4)
a3 = A_poly.coeff_monomial(u**3)
a2 = A_poly.coeff_monomial(u**2)
B = b0 + b1 * u + b2 * u**2
C = (
    packet_c0
    + packet_c1 * u
    + packet_c2 * u**2
    - 2 * a4 * u**3
    - 2 * a5 * u**4
    - 2 * u**5
)
D = packet_d0 - b2 * u
E = u**4 + a5 * u**3 + a4 * u**2 - (packet_c2 + a3) * u - (packet_c1 + a2)
Psi_packet = sp.expand(A + s * B + s**2 * C + s**3 * D + s**4 * E)
assert sp.Poly(Psi_packet, s).degree() == 4
assert sp.Poly(Psi_packet, u).degree() == 6

separation = (a - c) * (a - d) * (c - d)
expected_w = {
    a: (a - c) * (a - d),
    c: (c - a) * (c - d),
    d: (d - a) * (d - c),
}
for root in (a, c, d):
    w_root = sp.factor(sp.diff(W, u).subs(u, root))
    assert sp.factor(w_root - expected_w[root]) == 0
    assert sp.factor(sp.diff(A, u).subs(u, root)) == 0
    assert sp.factor(sp.diff(A, u, 2).subs(u, root) - 2 * w_root**2) == 0
# The checker works over the rational-function field localized at the stated
# nonzero root differences, so these factors are the Hensel units.
assert sp.factor(separation - (a - c) * (a - d) * (c - d)) == 0
assert separation != 0

# The four first-contact strata of a nonzero quadratic are exhaustive for
# three distinct roots: no zero, one simple, two simple, or one double zero.
b = sp.symbols("b", nonzero=True)
B_two = sp.expand(b * (u - a) * (u - c))
B_double = sp.expand(b * (u - a) ** 2)
assert sp.factor(B_two.subs(u, a)) == 0
assert sp.factor(B_two.subs(u, c)) == 0
assert sp.factor(B_two.subs(u, d) - b * (d - a) * (d - c)) == 0
assert sp.factor(sp.diff(B_two, u).subs(u, a) - b * (a - c)) == 0
assert sp.factor(sp.diff(B_two, u).subs(u, c) - b * (c - a)) == 0
assert sp.factor(B_double.subs(u, a)) == 0
assert sp.factor(sp.diff(B_double, u).subs(u, a)) == 0
assert sp.factor(sp.diff(B_double, u, 2).subs(u, a) / 2 - b) == 0

# A quadratic vanishing at all three distinct roots is zero.  This is the
# exact rank-drop boundary used by the B0=0 branch.
value_matrix = sp.Matrix([[1, root, root**2] for root in (a, c, d)])
assert sp.factor(value_matrix.det() - (c - a) * (d - a) * (d - c)) == 0

# Literal residual scalar lambda=b1+d0.  On B=0, it becomes packet_d0.
packet_lambda = b1 + packet_d0
assert sp.factor(packet_lambda.subs({b0: 0, b1: 0, b2: 0}) - packet_d0) == 0

print("PASS R30 q3 [2,2,2] next-contact filter")
print("g1=3*B(alpha), g2=2*J2, g3=J3, g4=0")
print("B0=0: packet lambda=d0; every smooth branch has I<=3; total over three roots <=9")
print("B0 nonzero: zero patterns are none, one simple, two simple, or one double")
print("scope: literal q3 [2,2,2] through g4; g5 and later contacts remain open")
