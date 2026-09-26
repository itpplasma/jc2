"""Exact check of the fixed-slice d=4 eighth-row elimination."""
import sympy as sp

s, t, b8 = sp.symbols("s t b8")
c = -3*s**2 + 2*s + 2
u = sp.Rational(-10571456, 531441)
v = sp.Rational(-45371264, 3720087)
A = -s**13 + u*s + v
U = sp.cancel((-2*A + sp.Rational(2, 7)*(s + 1)*sp.diff(A, s))/c)
V = sp.cancel(U - sp.diff(A, s)/7)
assert sp.Poly(U, s).degree() == 11
assert sp.Poly(V, s).degree() == 12

chi = s + s**3*t
y = s**2*t
L = sp.expand(chi*sum((-y)**j for j in range(6)))
rho = s**6*(s - 1)**2
P = sp.expand(L + (A + s**13)*t**6 + U*t**7 + rho**2*t**8)
Q0 = sp.expand(L + 1 + t + (A + s**13)*t**6 + V*t**7 + rho**3*t**12)
Q = sp.expand(Q0 + b8*t**8)

def coeff(F, n):
    return sp.Poly(sp.expand(F), t).coeff_monomial(t**n)

g8 = coeff(Q**2 - P**3, 8)
J7 = coeff(sp.diff(P, s)*sp.diff(Q, t) - sp.diff(P, t)*sp.diff(Q, s), 7)
F = sp.expand(2*V - 3*s**2*rho**2)
K = coeff(sp.diff(P, s)*sp.diff(Q0, t) - sp.diff(P, t)*sp.diff(Q0, s), 7)
assert sp.expand(g8 - F - 2*(s + 1)*b8) == 0
assert sp.expand(J7 - K - 8*b8) == 0
assert sp.factor(F.subs(s, -1)) == sp.Rational(-100471778, 3720087)
assert sp.factor((K - 4*F/(s + 1)) - J7.subs(b8, -F/(2*(s + 1)))) == 0

# If both eighth coefficients are released, the two row coefficient matrix
# degenerates exactly on c=0. Keep this stratum undivided.
x, yy = sp.symbols("a8 b8")
M = sp.Matrix([[-3*s**2, 2*(s + 1)], [-8, 8]])
assert sp.factor(M.det() - 8*c) == 0

print("g8 = F + 2(s+1)b8; J[t^7] = K + 8b8")
print("F(-1) =", F.subs(s, -1), "; polynomial b8 cannot solve g8=0")
print("released-(a8,b8) determinant = 8c; degenerate stratum retained undivided")
