#!/usr/bin/env python3
"""Exact symbolic checks for packet 05's one-step resonance trap."""
import sympy as sp

W = sp.symbols("W")
n, a0, a1, b2, b3, h0, h1, rho, r3 = sp.symbols(
    "n a0 a1 b2 b3 h0 h1 rho r3", nonzero=True
)
x0, x1, y0, y1 = sp.symbols("x0 x1 y0 y1")

# Local target normalization at a simple common critical point:
# g=W, a(0)=a0!=0, b(0)=b'(0)=0.
g = W
a = a0 + a1*W
b = b2*W**2 + b3*W**3
h = h0 + h1*W
A1 = sp.expand(a*h)
B1 = sp.expand(b*h)

# First change at row n.
X = x0 + x1*W
Y = y0 + y1*W
R = rho*W**2 + r3*W**3

# Cancelling the row-(n-1) defect means n*g*(X*b-Y*a)=-R.
E = sp.expand(n*g*(X*b-Y*a) + R)
assert sp.expand(E.coeff(W, 1) + a0*n*y0) == 0
assert sp.expand(E.coeff(W, 2) - (-a0*n*y1 - a1*n*y0 + rho)) == 0

# Since R/g vanishes at W=0, coefficient W gives y0=0; then coefficient W^2
# gives y1=rho/(n*a0).
Ysol = sp.expand(rho*W/(n*a0))

# Difference in the next lower forcing, before the row-(n+1) top correction.
S = sp.expand(
    A1*sp.diff(Ysol, W) - B1*sp.diff(X, W)
    + n*(X*sp.diff(B1, W) - Ysol*sp.diff(A1, W))
)
assert sp.simplify(S.subs(W, 0) - h0*rho/n) == 0

# Named packet-04 instance.  R=-21W^2, h(0)=c, n=11.
c, lam = sp.symbols("c lam", nonzero=True)
n0 = 11
rho0 = -21
predicted = sp.Rational(rho0, n0)*c
assert predicted == -sp.Rational(21, 11)*c

# Native direction x^9 y-x^7 has terminal row B_11=lambda*W.  Its row-10
# contribution is -22 lambda W^2, so lambda=-21/22 cancels the old -21W^2
# defect in the sign convention of packet 05; the next constant is 2c lambda.
lam0 = -sp.Rational(21, 22)
assert sp.expand(2*c*lam0 - predicted) == 0

print("PASS degenerate-cusp one-step resonance trap")
print("generic next cokernel class = h(omega)*((R/g)'(omega))/n")
print("named packet-04 class = -21*c/11")
