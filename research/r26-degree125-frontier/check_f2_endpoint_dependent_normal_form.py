#!/usr/bin/env python3
"""Exact scoped checks for R26 note 18: dependent endpoint normal form."""

import sympy as sp

t, w, k = sp.symbols("t w k")
lamP = sp.symbols("lambda_P", nonzero=True)
h = sp.Function("h")(t, w)

# Every dependent resonance mode is killed exactly by the toric numerator.
p = lamP * h**3
qk = t ** (5 * k) * h ** (5 - k)
F = (
    -15 * p * sp.diff(qk, w)
    + 25 * sp.diff(p, w) * qk
    + t * (sp.diff(p, t) * sp.diff(qk, w) - sp.diff(p, w) * sp.diff(qk, t))
)
assert sp.factor(F) == 0

# The depth-36 residual rho=A/c^2 converts
# 5*c*rho' + 11*c'*rho = K/c^2 into 5*c*A' + c'*A = K.
c = sp.Function("c")(w)
A = sp.Function("A")(w)
rho = A / c**2
lhs_rho = 5 * c * sp.diff(rho, w) + 11 * sp.diff(c, w) * rho
lhs_A = (5 * c * sp.diff(A, w) + sp.diff(c, w) * A) / c**2
assert sp.simplify(lhs_rho - lhs_A) == 0

# [2,2] coefficient matrix and determinant.
a, b, gamma, K, A1, A2 = sp.symbols("a b gamma K A1 A2", nonzero=True)
c22 = gamma * w * (w - a) ** 2 * (w - b) ** 2
Ar22 = A1 / (w - a) + A2 / (w - b)
eq22 = sp.cancel(5 * c22 * sp.diff(Ar22, w) + sp.diff(c22, w) * Ar22 - K)
num22, den22 = sp.fraction(eq22)
assert den22 == 1
M22 = sp.Matrix(
    [
        [-3 * a + 2 * b, 2 * a - 3 * b],
        [4 * a * b - 2 * b**2, -2 * a**2 + 4 * a * b],
    ]
)
assert sp.simplify(
    sp.factor(M22.det()) - 6 * (a - b) * (a**2 - 3 * a * b + b**2)
) == 0

# [2,2] converse under a^2-3ab+b^2=0.
u = -K / (3 * gamma * a**2 * b)
v = -K / (3 * gamma * a * b**2)
eq22c = sp.cancel(
    5 * c22 * sp.diff(u / (w - a) + v / (w - b), w)
    + sp.diff(c22, w) * (u / (w - a) + v / (w - b))
    - K
)
num22c = sp.factor(sp.fraction(eq22c)[0])
assert sp.rem(
    sp.Poly(num22c, a),
    sp.Poly(a**2 - 3 * a * b + b**2, a),
).as_expr() == 0

# [2,1,1] coefficient equations.
a, b, d, gamma, K, A1 = sp.symbols("a b d gamma K A1", nonzero=True)
c211 = gamma * w * (w - a) ** 2 * (w - b) * (w - d)
Ar211 = A1 / (w - a)
eq211 = sp.cancel(5 * c211 * sp.diff(Ar211, w) + sp.diff(c211, w) * Ar211 - K)
num211, den211 = sp.fraction(eq211)
assert den211 == 1
coeff211 = sp.Poly(sp.expand(num211), w).all_coeffs()
assert sp.factor(coeff211[0] / (A1 * gamma)) == -3 * a + b + d
assert sp.factor(coeff211[1] / (2 * A1 * gamma)) == a * b + a * d - b * d

# [2,1,1] converse under b+d=3a and bd=3a^2.
u = -K / (3 * gamma * a**3)
eq211c = sp.cancel(
    5 * c211 * sp.diff(u / (w - a), w)
    + sp.diff(c211, w) * u / (w - a)
    - K
)
num211c = sp.factor(sp.fraction(eq211c)[0])
subs = sp.factor(num211c.subs(d, 3 * a - b))
rem = sp.rem(
    sp.Poly(subs, b),
    sp.Poly(b**2 - 3 * a * b + 3 * a**2, b),
).as_expr()
assert sp.factor(rem) == 0

print("PASS: dependent resonance modes have zero toric Jacobian")
print("PASS: depth-36 residual reduces to 5*c*A'+c'*A=K")
print("PASS: S22 determinant gives the golden root relation")
print("PASS: S22 golden relation has an explicit rational solution")
print("PASS: S211 coefficient equations give b+d=3a and bd=3a^2")
print("PASS: S211 passport has an explicit rational solution")
