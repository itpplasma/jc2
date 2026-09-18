#!/usr/bin/env python3
"""Scoped exact checks for note 26 top-resonance elimination."""

import sympy as sp

w = sp.symbols("w")
c1, c2, a, b2, b1, K, gamma = sp.symbols(
    "c1 c2 a b2 b1 K gamma", nonzero=True
)

# 1. Local reciprocal expansions.
c = c1*w + c2*w**2
inv_c = sp.series(1/c, w, 0, 2).removeO().expand()
inv_c2 = sp.series(1/c**2, w, 0, 1).removeO().expand()
assert sp.simplify(inv_c.coeff(w, -1) - 1/c1) == 0
assert sp.simplify(inv_c2.coeff(w, -2) - 1/c1**2) == 0
assert sp.simplify(inv_c2.coeff(w, -1) + 2*c2/c1**3) == 0

# 2. beta6 cancels the unique depth-30 simple pole.
beta6 = -c1*a
q30_residue = sp.simplify(a + beta6/c1)
assert q30_residue == 0

# 3. beta7 cancels the depth-35 double pole and leaves the stated simple condition.
beta7 = -c1**2*b2
q35_double = sp.simplify(b2 + beta7/c1**2)
q35_simple = sp.simplify(b1 + beta7*(-2*c2/c1**3))
assert q35_double == 0
assert sp.simplify(q35_simple - (b1 + 2*c2*b2/c1)) == 0

# 4. Verify the w=0 S211 target from the exact rational correction.
# Here s=w-1 and 1+s^3 = w*(w^2-3w+3).
s = w - 1
C0 = K/(3*gamma**3)
minus_rho = C0/(s**5*(1+s**3)**2)
pp = sp.series(minus_rho, w, 0, 0).removeO().expand()
assert sp.simplify(pp.coeff(w, -2) + K/(27*gamma**3)) == 0
assert sp.simplify(pp.coeff(w, -1) + 7*K/(27*gamma**3)) == 0

# 5. High resonance shapes.
t = sp.symbols("t")
c0, h1, h2, h3, h4, h5, h6 = sp.symbols(
    "c0 h1 h2 h3 h4 h5 h6", nonzero=True
)
h = c0 + h1*t + h2*t**2 + h3*t**3 + h4*t**4 + h5*t**5 + h6*t**6
T5 = sp.series(1/h, t, 0, 6).removeO().expand().coeff(t, 5)
T6 = sp.series(1/h, t, 0, 7).removeO().expand().coeff(t, 6)
U1 = sp.series(1/h**2, t, 0, 2).removeO().expand().coeff(t, 1)
assert sp.simplify(U1 + 2*h1/c0**3) == 0
# The h5/h6 part of T6 is exactly -h6/c^2 + 2 h1 h5/c^3.
hi = sp.expand(T6.coeff(h6)*h6 + T6.coeff(h5)*h5)
assert sp.simplify(hi - (-h6/c0**2 + 2*h1*h5/c0**3)) == 0

print("S211 top-resonance elimination: 5/5 PASS")
