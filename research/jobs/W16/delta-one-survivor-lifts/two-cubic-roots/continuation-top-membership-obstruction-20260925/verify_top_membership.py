#!/usr/bin/env python3
"""Exact symbolic check of the two leading coefficients in the top H rows."""

import sympy as sp

n, alpha, beta = sp.symbols("n alpha beta", nonzero=True)
p = 4 * n
q = 10 * n

# From A2=0, lc(A0)=alpha, lc(A1)=p*alpha.
kp_top = sp.factor(-(p - 1) * (p * alpha) + p * (p - 1) * alpha / 2)
assert sp.factor(kp_top + p * (p - 1) * alpha / 2) == 0

# From beta^2=lambda*alpha^5 and the displayed B1,B2 formulas:
# lc(B0)=beta, lc(B1)=q*beta, lc(B2)=30*n^2*beta.
kq_top = sp.factor(30 * n**2 * beta - (q - 1) * q * beta + q * (q - 1) * beta / 2)
assert sp.factor(kq_top + 5 * n * (4 * n - 1) * beta) == 0

# Both factors multiplying the nonzero constants are nonzero for integer n>=2.
assert sp.factor(p * (p - 1) / 2) == 2 * n * (4 * n - 1)
assert sp.factor(5 * n * (4 * n - 1)) == 5 * n * (4 * n - 1)

assert kp_top.subs({n: 2, alpha: 1}) == -28
assert kq_top.subs({n: 2, beta: 1}) == -70
print("PASS: exact top coefficients are -p(p-1)alpha/2 and -5n(4n-1)beta")
