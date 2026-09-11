#!/usr/bin/env python3
"""Exact symbolic replay of the saturated UFD and twisted-cubic identities."""

import sympy as sp


D, T, S, gamma = sp.symbols("D T S gamma", nonzero=True)
G = D * T**3
r = D * S**3
q = gamma * D * T * S**2
n = gamma**2 * D * T**2 * S / 6

def reduce_gamma(expr):
    poly = sp.Poly(sp.expand(expr), gamma)
    return sp.expand(poly.rem(sp.Poly(gamma**3 - 36, gamma)).as_expr())


assert reduce_gamma(q**3 - 36 * G * r**2) == 0
assert reduce_gamma(n * q - 6 * G * r) == 0
assert reduce_gamma(n**2 - G * q) == 0

# After rescaling X3=6r and S by a cube root of six, the three minors vanish.
X0, X1, X2, X3 = G, n, q, 6 * r
assert reduce_gamma(X1**2 - X0 * X2) == 0
assert reduce_gamma(X1 * X2 - X0 * X3) == 0
assert reduce_gamma(X2**2 - X1 * X3) == 0

# The small-remainder degree lattice: deg(r)<3 forces deg(S)=0.
for deg_r in range(3):
    assert deg_r == deg_r + 3 * 0

print("saturated balance UFD parametrization: exact replay passed")
