#!/usr/bin/env python3
"""Scoped algebra checks for note 23.

This verifies the normalization identities and the unique integral resonance.
It is not a JC2 proof and does not attach the theorem to any unverified route.
"""

import sympy as sp

# Endpoint-index identity.
d, r, s = sp.symbols("d r s", integer=True, positive=True)
N = 1 + d*(r + s - 1)
assert sp.simplify(N - d*(r + s - 1)) == 1

# Transformation A=c^(r-1) rho gives coefficient one on c' A.
c, cp, A, Ap, K = sp.symbols("c cp A Ap K", nonzero=True)
rho = A*c**(-(r-1))
rhop = Ap*c**(-(r-1)) - (r-1)*A*cp*c**(-r)
lhs = sp.expand(d*c*rhop + (N-s*d)*cp*rho)
reduced = sp.simplify(lhs*c**(r-1))
assert sp.simplify(reduced - (d*c*Ap + cp*A)) == 0

# Integral resonance d-(d-1)e=0 with d,e>=2 is uniquely (2,2).
sol = []
for di in range(2, 30):
    for ei in range(2, 30):
        if di - (di-1)*ei == 0:
            sol.append((di, ei))
assert sol == [(2, 2)]

# Exact integrating-factor identity in the resonant cell c=u^2 v^2.
u = sp.symbols("u")
v = sp.Function("v")(u)
AA = sp.Function("A")(u)
cc = u**2*v**2
expr = sp.simplify(2*cc*sp.diff(AA, u) + sp.diff(cc, u)*AA)
assert sp.simplify(expr - 2*u*v*sp.diff(u*v*AA, u)) == 0

# A Laurent derivative has no u^-1 coefficient: d/du u^n=n u^(n-1),
# and n-1=-1 implies n=0, whose derivative coefficient is zero.
for n in range(-20, 21):
    exponent = n - 1
    coeff = n
    if exponent == -1:
        assert coeff == 0

print("PASS: universal endpoint ODE and unique d=2 double-root resonance")
