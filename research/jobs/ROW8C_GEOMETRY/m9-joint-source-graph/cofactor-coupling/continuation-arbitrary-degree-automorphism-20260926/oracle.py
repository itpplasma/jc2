"""Exact sparse-polynomial oracle for the degree-19 same-source calibration."""
from collections import defaultdict

# Polynomials in x,y: dict[(x_degree,y_degree)] -> integer coefficient.
def add(a, b):
    c = defaultdict(int, a)
    for m, v in b.items():
        c[m] += v
    return {m: v for m, v in c.items() if v}

def scale(a, k):
    return {m: k*v for m, v in a.items() if k*v}

def mul(a, b):
    c = defaultdict(int)
    for (i, j), u in a.items():
        for (k, ell), v in b.items():
            c[i+k, j+ell] += u*v
    return {m: v for m, v in c.items() if v}

def deriv(a, axis):
    c = {}
    for (i, j), v in a.items():
        e = (i, j)[axis]
        if e:
            m = (i-1, j) if axis == 0 else (i, j-1)
            c[m] = e*v
    return c

n = 19
one, x, y = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
xn = {(n, 0): 1}
P = x
Q = add(y, xn)
Px, Py, Qx, Qy = deriv(P, 0), deriv(P, 1), deriv(Q, 0), deriv(Q, 1)
J = add(mul(Px, Qy), scale(mul(Py, Qx), -1))
assert J == one

# Actual primitive equations on the common graph:
# Ex= X-U; Ey=Y-V+U^n. Their evaluated derivative data are exact.
ExU, ExV, ExX = -1, 0, 1
EyU = {(n-1, 0): n}
EyV, EyY = {(0, 0): -1}, 1
mixed = add(scale(EyV, ExU), scale(EyU, -ExV))
assert mixed == {(0, 0): 1} == scale(one, ExX*EyY)
assert EyU == {(n-1, 0): n}  # evaluated derivative of U^n at U=P=x

# Full reduced nodal pullback H=G(P,Q); here it has one actual factor, cofactor 1.
P1 = add(P, one)
H = add(mul(Q, Q), scale(mul(P, mul(P1, P1)), -1))
# Differentiate the expanded H independently and compare with chain-rule gradients.
# G_P for G=Q^2-P(P+1)^2 is -(P+1)(3P+1).
G_P = scale(mul(P1, add(scale(P, 3), one)), -1)
G_Q = scale(Q, 2)
for axis, source_derivative in ((0, Px), (1, Py)):
    expanded = deriv(H, axis)
    pulled = add(mul(G_P, source_derivative), mul(G_Q, (Qx, Qy)[axis]))
    assert expanded == pulled

print(f"PASS: exact coefficient oracle, n={n}, deg(Q)={n}, J=1")
print(f"PASS: same-graph mixed determinant={mixed[(0, 0)]}=Ex_X*Ey_Y/J")
print(f"PASS: full nodal pullback has {len(H)} nonzero coefficients; both cofactor-gradient rows agree")
