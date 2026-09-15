#!/usr/bin/env python3
"""Exact symbolic checks for R10-10 note 13."""
import sympy as sp


def must_zero(name, expr):
    v = sp.factor(sp.expand(expr))
    if v != 0:
        raise AssertionError(f"{name}: {v}")
    print(f"PASS {name}")

A, Ap, q, m, b, y = sp.symbols("A Ap q m b y")
E = sp.expand(
    6*(A-q**2/sp.Integer(4)+m*q/sp.Integer(4)-b*y/sp.Integer(6))**2
    - 4*y*A*Ap
    - 6*(m*q/sp.Integer(4)-b*y/sp.Integer(6))**2
    + b*y*q**2 - 3*m*b*y**2*q - 6*b**2*y**3
)
N = 2*y*A*Ap - 3*A**2 + b*y*A + 3*b**2*y**3
Jq = q**3 - 2*m*q**2 + 4*b*y*q - 8*A*q + 8*m*A - 8*m*b*y**2
must_zero("off-shell factor identity", 8*E + 16*N - 3*q*Jq)

# Riccati reduction after A=b*y*X.
X, Xp = sp.symbols("X Xp")
N_scaled = sp.expand(N.subs({A:b*y*X, Ap:b*(X+y*Xp)}))
must_zero(
    "q-root Riccati numerator",
    N_scaled - b**2*y**2*(2*y*X*Xp-X**2+X+3*y),
)

# Quartic selected-factor pullback.
z, xi, u = sp.symbols("z xi u", nonzero=True)
P = z**4 + u*z**3 - z**2 + u*z
C = z**3 + u*z**2 - z + u
Q = 2*xi*C
pull = sp.expand(Jq.subs({q:Q, m:u*xi, b:xi**2, y:P, A:0}))
must_zero("quartic pullback", pull-8*xi**3*z**3*C**2)

# A-side source unit congruence follows polynomially after A=0, E=0.
# Here we check its pullback representative directly.
must_zero(
    "A-side unit pullback",
    Q*(8*xi**3*z**3*C**2)-16*xi**4*P**3,
)

print("4 PASS, 0 FAIL")
