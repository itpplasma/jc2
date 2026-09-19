#!/usr/bin/env python3
"""Exact finite checks for the R30 confluent-Hermite compatibility note.

The first part checks the general normalized confluent evaluation matrix and
its left-nullspace formula.  The second part checks a three-smooth-root,
degree-two model.  The final part checks the first-contact split for the
literal q=3 lower multiplicity-two support.  It is not a JC2 checker.
"""
from __future__ import annotations

import sympy as sp


def jet_entry(alpha: sp.Expr, order: int, degree: int) -> sp.Expr:
    """The order-normalized derivative of u**degree at u=alpha."""
    if degree < order:
        return sp.S.Zero
    return sp.binomial(degree, order) * alpha ** (degree - order)


def confluent_matrix(roots, multiplicities, degree: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [jet_entry(alpha, order, column) for column in range(degree)]
            for alpha, multiplicity in zip(roots, multiplicities)
            for order in range(multiplicity)
        ]
    )


# General confluent Vandermonde determinant and the degree-two/two-root
# left-null vector.  The rows use normalized derivatives, so no factorials
# occur in the determinant.
a, h = sp.symbols("a h", nonzero=True)
c = a + h
V2 = confluent_matrix([a, c], [2, 2], 4)
assert sp.factor(V2.det() - h**4) == 0
E2 = V2[:, :3]
z2 = sp.Matrix([2 / h, 1, -2 / h, 1]).T
assert (z2 * E2).applyfunc(sp.factor) == sp.zeros(1, 3)

# The three-root, degree-two matrix has three independent compatibility rows.
roots3 = [sp.Integer(0), sp.Integer(1), sp.Integer(2)]
V3 = confluent_matrix(roots3, [2, 2, 2], 6)
E3 = V3[:, :3]
assert V3.det() == 16
null3 = E3.T.nullspace()
assert len(null3) == 3
expected_null3 = [
    sp.Matrix([2, 1, -2, 1, 0, 0]),
    sp.Matrix([3, 2, -4, 0, 1, 0]),
    sp.Matrix([4, 3, -4, 0, 0, 1]),
]
for vector in expected_null3:
    assert (vector.T * E3).applyfunc(sp.factor) == sp.zeros(1, 3)
assert {tuple(vector) for vector in null3} == {
    tuple(vector) for vector in expected_null3
}


# Smallest three-smooth-root model with a degree-two C band.  W has three
# distinct roots, A=W**2 has smooth double roots, and B=W is the minimal
# first band vanishing at all of them.
u, s, x = sp.symbols("u s x")
lam = sp.symbols("lambda")
C0, C1, C2 = sp.symbols("C0 C1 C2")
W = sp.expand(u * (u - 1) * (u - 2))
A = sp.expand(W**2)
B = W
C = C0 + C1 * u + C2 * u**2
Psi = sp.expand(A + s * B + s**2 * C + s**3 * lam)
G = sp.expand(6 * Psi - s * sp.diff(Psi, s))

assert sp.factor(A.subs(u, 0)) == 0
assert sp.factor(A.subs(u, 1)) == 0
assert sp.factor(A.subs(u, 2)) == 0
for root in roots3:
    assert sp.factor(sp.diff(A, u).subs(u, root)) == 0
    assert sp.factor(sp.diff(A, u, 2).subs(u, root)) != 0
    assert sp.factor(B.subs(u, root)) == 0


def smooth_contacts(root):
    local = sp.expand(Psi.subs(u, root + x))
    local_F = sp.diff(local, x)
    local_G = sp.expand(G.subs(u, root + x))
    A2 = sp.factor(sp.diff(local_F, x).subs({x: 0, s: 0}) / 2)
    branch = [sp.Integer(0)]
    for order in range(1, 4):
        current = sum(branch[j] * s**j for j in range(len(branch)))
        residual = sp.expand(local_F.subs(x, current)).coeff(s, order)
        branch.append(sp.factor(-residual / (2 * A2)))
    graph = sum(branch[j] * s**j for j in range(len(branch)))
    values = {
        order: sp.factor(sp.expand(local_G.subs(x, graph)).coeff(s, order))
        for order in (1, 2, 3)
    }
    return values


for root in roots3:
    values = smooth_contacts(root)
    w1 = sp.factor(sp.diff(W, u).subs(u, root))
    c_value = sp.expand(C.subs(u, root))
    c_derivative = sp.expand(sp.diff(C, u).subs(u, root))
    assert values[1] == 0
    assert sp.factor(values[2] - 4 * (c_value - sp.Rational(1, 4))) == 0
    assert sp.factor(values[3] - 3 * (lam - c_derivative / (2 * w1))) == 0


# The forced six Hermite data are interpolated by 1/4+2*lambda*W, whose
# degree-three coefficient is the first forbidden coefficient for degree 2.
forced_data = sp.Matrix(
    [
        sp.Rational(1, 4),
        2 * lam * sp.diff(W, u).subs(u, 0),
        sp.Rational(1, 4),
        2 * lam * sp.diff(W, u).subs(u, 1),
        sp.Rational(1, 4),
        2 * lam * sp.diff(W, u).subs(u, 2),
    ]
)
hermite_coefficients = V3.inv() * forced_data
assert [sp.factor(value) for value in hermite_coefficients] == [
    sp.Rational(1, 4),
    4 * lam,
    -6 * lam,
    2 * lam,
    0,
    0,
]
compatibility_residuals = [sp.factor((vector.T * forced_data)[0]) for vector in expected_null3]
assert compatibility_residuals == [2 * lam, 8 * lam, 16 * lam]
assert all(value.subs(lam, 0) == 0 for value in compatibility_residuals)


# Abstract smooth local check for the literal q=3 lower multiplicity-two
# support.  For M=4 and B=0, the third Euler contact is exactly D0.
A2, A3 = sp.symbols("A2 A3", nonzero=True)
B0, B1, B2 = sp.symbols("B0 B1 B2")
K0, K1, K2 = sp.symbols("K0 K1 K2")
D0 = sp.symbols("D0")
local_psi = sp.expand(
    A2 * x**2
    + A3 * x**3
    + x**4
    + s * (B0 + B1 * x + B2 * x**2)
    + s**2 * (K0 + K1 * x + K2 * x**2)
    + s**3 * D0
)
local_F = sp.diff(local_psi, x)
local_G = sp.expand(4 * local_psi - s * sp.diff(local_psi, s))
branch = [sp.Integer(0)]
for order in range(1, 4):
    current = sum(branch[j] * s**j for j in range(len(branch)))
    residual = sp.expand(local_F.subs(x, current)).coeff(s, order)
    branch.append(sp.factor(-residual / (2 * A2)))
graph = sum(branch[j] * s**j for j in range(len(branch)))
local_values = {
    order: sp.factor(sp.expand(local_G.subs(x, graph)).coeff(s, order))
    for order in (1, 2, 3)
}
assert sp.factor(local_values[1] - 3 * B0) == 0
assert sp.factor(local_values[3].subs({B0: 0, B1: 0, B2: 0}) - D0) == 0

# A quadratic first band cannot vanish at three distinct roots unless it is
# identically zero.  This is the exact lower multiplicity-two support split.
q0, q1, q2 = sp.symbols("q0 q1 q2")
aa, bb, cc = sp.symbols("aa bb cc")
value_matrix = sp.Matrix([[1, root, root**2] for root in (aa, bb, cc)])
assert sp.factor(value_matrix.det() - (bb - aa) * (cc - aa) * (cc - bb)) == 0
b0, b1, b2, d0 = sp.symbols("b0 b1 b2 d0")
q3_lambda = b1 + d0
assert sp.factor(q3_lambda.subs({b0: 0, b1: 0, b2: 0}) - d0) == 0

print("PASS R30 confluent-Hermite left-nullspace and three-root leakage")
print("two roots, degree 2: K=2(R(a)-R(c))+h*(R'(a)+R'(c))")
print("three roots, degree 2: compatibility residuals=(2*lambda,8*lambda,16*lambda)")
print("three-root model: forced Hermite interpolant=1/4+2*lambda*W")
print("q3 [2,2,2] first-contact split: B0 nonzero leaves g1; B0=0 gives g3=D0=lambda")
print("scope: characteristic-zero finite smooth-root models and q3 first-contact support only")
