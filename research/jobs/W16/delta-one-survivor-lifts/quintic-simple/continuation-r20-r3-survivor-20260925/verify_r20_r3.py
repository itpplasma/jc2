#!/usr/bin/env python3
"""Exact coefficient checks for the quintic-simple R20/R3 survivor."""
import sympy as sp

s, z = sp.symbols("s z")
eta, gamma = sp.symbols("eta gamma")
J = sp.Function("J")(s)
L = sp.Function("L")(s)
x, y = s - 2, s - 5
rho = x**5 * y
Z = eta * (2*x + 3) / (27*x**4)

A0, B0, G0 = rho**6, rho**4, rho**3
A1, B1 = 12*rho**4*J, 8*rho**2*J
A2 = 36*rho**2*J**2 + rho**3*L
B2 = 8*J**2 + sp.Rational(2, 3)*rho*L
G1 = 6*rho*J + rho**3*Z
kappa = -2*eta
G2 = L/2 + sp.Rational(5, 27)*eta*x*y*(2*x + 3)*J + gamma*rho**2

# Direct corrected J2 check, including the h(h-1)=6 right-side factor.
J2 = (4*sp.diff(A0, s)*G2 - 12*A0*sp.diff(G2, s)
      + 5*sp.diff(A1, s)*G1 - 11*A1*sp.diff(G1, s)
      + 6*sp.diff(A2, s)*G0 - 10*A2*sp.diff(G0, s)
      - 6*kappa*B0*B1)
assert sp.cancel(J2) == 0

# One coefficient array; its unspecified intervening power rows are not tested.
B3 = sp.Integer(0)
A3 = 16*J**3 + 4*rho*J*L
A4 = A5 = sp.Integer(0)
A6 = (3*B2 - G0)/2
A7 = -G1/2
A8, A9, A10, A11, A12 = -G2/2, 0, 0, 0, 1
A = [A0, A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12]
B = [B0, B1, B2, B3, 0, 0, 0, 0, 1]
Ap = sum(c*z**i for i, c in enumerate(A))
Bp = sum(c*z**i for i, c in enumerate(B))
R = sp.Poly(sp.expand(Bp**3 - Ap**2), z)
for m in (0, 1, 2, 3):
    assert sp.cancel(R.nth(m)) == 0
assert sp.cancel(R.nth(18) - G0) == 0
assert sp.cancel(R.nth(19) - G1) == 0
assert sp.cancel(R.nth(20) - G2) == 0

print("PASS: corrected J2 fixes the displayed polynomial G2.")
print("PASS: one array satisfies R0,R1,R2,R3 and R18,R19,R20.")
print("LIMIT: R4..R17 and all remaining membership/endpoints are unchecked.")
