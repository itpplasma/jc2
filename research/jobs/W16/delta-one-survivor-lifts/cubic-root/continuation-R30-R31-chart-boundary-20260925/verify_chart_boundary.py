#!/usr/bin/env python3
"""Exact chart projection of the cubic-root R30/R31 zero rows."""

import sympy as sp


u, c, s, t, a = sp.symbols("u c s t a")
alpha, beta, c0, kappa = sp.symbols(
    "alpha beta c0 kappa", nonzero=True
)
gamma = kappa * beta / (3 * alpha)
sub = {s: 1 / u, t: u**3 * c - u**2}

# Same-array W coefficients fixed by R28/R29 and the G2=G3=0 slice.
w8 = c0 * (s - a) ** 12
w7 = gamma * (s - a) ** 10
W_top = w8 * t**8 + w7 * t**7
K_top = sp.expand(W_top.subs(sub))

expected_c6 = u**10 * (-7 * gamma * (1 - a*u)**10 + 28*c0*(1 - a*u)**12)
expected_c5 = u**9 * (21 * gamma * (1 - a*u)**10 - 56*c0*(1 - a*u)**12)
assert sp.expand(K_top.coeff(c, 6) - expected_c6) == 0
assert sp.expand(K_top.coeff(c, 5) - expected_c5) == 0

# Terms w_0,...,w_4 have c-degree at most 4 after chart substitution;
# w_5=w_6=0. Mutating either zero row changes its corresponding coefficient.
delta5, delta6 = sp.symbols("delta5 delta6")
bad_w5 = sp.expand((W_top + delta5*t**5).subs(sub))
bad_w6 = sp.expand((W_top + delta6*t**6).subs(sub))
assert sp.expand(bad_w5.coeff(c, 5) - expected_c5) == delta5 * u**15
assert sp.expand(bad_w6.coeff(c, 6) - expected_c6) == delta6 * u**18

# Exact starting orders of the four top c-coefficients.
for j, order in ((8, 12), (7, 11), (6, 10), (5, 9)):
    coeff = sp.expand(K_top.coeff(c, j))
    poly = sp.Poly(coeff, u)
    assert all(poly.nth(i) == 0 for i in range(order))

print("PASS: direct chart expansion gives the exact R30/R31 c^6 and c^5 rows")
print("PASS: nonzero w5/w6 mutations are detected independently")
print("PASS: c^8,c^7,c^6,c^5 vanish to u-orders at least 12,11,10,9")
print("LIMIT: no high-fiber, remaining R/J/H elimination or survivor verdict")
