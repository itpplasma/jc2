import sympy as sp

s, t, X, Y, Z = sp.symbols("s t X Y Z")
n = sp.symbols("n", integer=True)
k = s**2*t + 1
p = k*(3*k - 2)
P = s*p
Q = t/(3*k - 2)**2
a = -sp.Rational(4, 27)
v = k**2*(k - 1)
W = t*(3*k + 1)/27

def jac(F, G, x, y):
    return sp.factor(sp.diff(F, x)*sp.diff(G, y) - sp.diff(F, y)*sp.diff(G, x))

assert sp.cancel(jac(P, Q, s, t)) == 1
assert sp.cancel(P**2*Q - (k**3-k**2)) == 0
assert sp.factor(v-a-(3*k-2)**2*(3*k+1)/27) == 0
assert sp.factor(P**2*W-v*(v-a)) == 0
assert sp.factor(jac(P, v, s, t)-P**2) == 0
assert sp.factor(jac(P, W, s, t)-(2*v-a)) == 0
assert sp.factor(jac(v, W, s, t)-2*P*W) == 0

# A generic differentiable symbol verifies the radial target identity.
f = sp.Function("f")
z = X*Y
A = X*f(z)
B = Y/f(z)
assert sp.simplify(jac(A, B, X, Y)) == 1

# Exact product and monomial order identities.
assert sp.cancel(A*B - X*Y) == 0
assert sp.expand((n + 1) + (-2)*n) == 1 - n
assert sp.expand((-n) + (-2)*(1 - n)) == n - 2
assert sp.expand((1 - n) + (n - 2)) == -1

m = sp.symbols("m", integer=True, positive=True)
Phi1 = X**m
Phi2 = Y/(m*X**(m-1))
assert sp.simplify(jac(Phi1, Phi2, X, Y)) == 1

print("PASS: cubic relation, canonical identities, and retained E valuations")
