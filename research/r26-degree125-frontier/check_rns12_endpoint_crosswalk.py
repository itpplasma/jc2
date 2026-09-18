#!/usr/bin/env python3
"""Scoped exact checks for note 24: RNS (1,2) endpoint crosswalk."""

import sympy as sp


tau, w = sp.symbols("tau w", nonzero=True)
r, s, delta = sp.symbols("r s delta", integer=True, positive=True)
kappa, lam = sp.symbols("kappa lam", nonzero=True)

# 1. Literal monomial chart x=tau, y=w*tau^-2 has determinant tau^-2.
x = tau
y = w * tau**-2
Jxy = sp.simplify(sp.diff(x, tau) * sp.diff(y, w) - sp.diff(x, w) * sp.diff(y, tau))
assert sp.simplify(Jxy - tau**-2) == 0

# 2. Verify the normalized numerator formula abstractly.
p = sp.Function("p")(tau, w)
q = sp.Function("q")(tau, w)
P = tau ** (-r * delta) * p
Q = tau ** (-s * delta) * q
J = sp.expand(sp.diff(P, tau) * sp.diff(Q, w) - sp.diff(P, w) * sp.diff(Q, tau))
F = (
    -r * delta * p * sp.diff(q, w)
    + s * delta * sp.diff(p, w) * q
    + tau * (sp.diff(p, tau) * sp.diff(q, w) - sp.diff(p, w) * sp.diff(q, tau))
)
assert sp.simplify(J - tau ** (-(r + s) * delta - 1) * F) == 0

# 3. Endpoint exponent follows from J(P,Q)=kappa and chart determinant tau^-2.
N = (r + s) * delta - 1
assert sp.simplify((-(r + s) * delta - 1) + N + 2) == 0

# 4. Check the A=c^(r-1) rho substitution in the endpoint row.
c = sp.Function("c")(w)
A = sp.Function("A")(w)
rho = A / c ** (r - 1)
left_rho = -delta * c * sp.diff(rho, w) + (1 - r * delta) * sp.diff(c, w) * rho
left_A = (-delta * c * sp.diff(A, w) - (delta - 1) * sp.diff(c, w) * A) / c ** (r - 1)
assert sp.simplify(left_rho - left_A) == 0

# 5. Resonance multiplier is delta-e.
e = sp.symbols("e", integer=True, positive=True)
mult = sp.expand(delta * (1 - e) + (delta - 1) * e)
assert sp.simplify(mult - (delta - e)) == 0

# 6. At e=delta and c=g^delta the transport is an exact derivative.
g = sp.Function("g")(w)
A0 = sp.Function("A0")(w)
resonant_left = delta * g**delta * sp.diff(A0, w) + (delta - 1) * sp.diff(g**delta, w) * A0
resonant_derivative = delta * g * sp.diff(g ** (delta - 1) * A0, w)
assert sp.simplify(resonant_left - resonant_derivative) == 0

# 7. Integer inequality used in the maximal-face audit: v>=u+1 => delta>=u+2>floor(u/2).
for u in range(1, 80):
    for v in range(u + 1, u + 8):
        dlt = 2 * v - u
        assert dlt >= u + 2
        assert dlt > u // 2

print("RNS (1,2) endpoint crosswalk: 7/7 PASS")
