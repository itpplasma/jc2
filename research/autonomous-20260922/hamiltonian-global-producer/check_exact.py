#!/usr/bin/env python3
"""Exact behavioral oracles for the two Hamiltonian transport controls."""

import sympy as S


def zero(expr):
    return S.cancel(expr) == 0


def require(expr, label):
    if not zero(expr):
        raise AssertionError(label)


x, y, z, t, p, q, s, c, u = S.symbols("x y z t p q s c u")

# Original plane map, with an independently explicit reverse-shear inverse.
a = x + t * y**2
P, Q = a, y + t * a**2
F = S.Matrix([P, Q])
J = F.jacobian([x, y])
X, Y = p - t * (q - t * p**2) ** 2, q - t * p**2
require(J.det() - 1, "plane Jacobian")
for expr, target in [(P, p), (Q, q)]:
    require(expr.subs({x: X, y: Y}, simultaneous=True) - target, "right inverse")
for expr, target in [(X, x), (Y, y)]:
    require(expr.subs({p: P, q: Q}, simultaneous=True) - target, "left inverse")

V = S.Matrix([-y**2 + 2 * t * y * a**2, -a**2])
require((J * V + F.diff(t))[0], "plane transport x")
require((J * V + F.diff(t))[1], "plane transport y")
H = t * y**3 / 3 + 2 * t * a**3 / 3
K = (a**3 - y**3) / 3
require(P * S.diff(Q, x) - S.diff(H, x), "action dx")
require(P * S.diff(Q, y) - x - S.diff(H, y), "action dy")
require(P * S.diff(Q, t) - S.diff(H, t) - K, "Hamiltonian generator")
require(S.diff(K, x) + V[1], "Hamiltonian dx")
require(S.diff(K, y) - V[0], "Hamiltonian dy")
require(V[0] + 2 * t * y * V[1] + y**2, "frozen conjugacy")

# Differentiate an explicit escaping orbit with the parameter t held fixed.
v = c / (1 + c * s)
orbit = {x: v - t * v**2, y: v}
require(S.diff(orbit[x], s) - V[0].subs(orbit, simultaneous=True), "frozen x orbit")
require(S.diff(orbit[y], s) - V[1].subs(orbit, simultaneous=True), "frozen y orbit")
if zero(S.diff(v, s) - v**2):
    raise AssertionError("mutated frozen equation unexpectedly accepted")

# The actual nonautonomous trajectory has the opposite, complete behavior.
trajectory = {x: X, y: Y}
require(S.diff(X, t) - V[0].subs(trajectory, simultaneous=True), "nonautonomous x")
require(S.diff(Y, t) - V[1].subs(trajectory, simultaneous=True), "nonautonomous y")

# Original C3 map; the trajectory is checked against its output polynomials,
# rather than against another implementation of the inverse ODE formula.
h = 1 + x * y
A = h**3 * z + y**2 * h * (4 + 3 * x * y)
B = y + 3 * x * h**2 * z + 3 * x * y**2 * (4 + 3 * x * y)
C = 2 * x - 3 * x**2 * y - x**3 * z
M = S.Matrix([C / 2, B, A])
JM = M.jacobian([x, y, z])
require(JM.det() - 1, "C3 Jacobian")
assert M.subs({x: 0, y: 0, z: 0}) == S.zeros(3, 1)
assert JM.subs({x: 0, y: 0, z: 0}) == S.eye(3)

r = -S.Rational(4, 27)
q1 = 1 / (u * (3 * u - 2))
q2 = -3 * r * t / u
q3 = r * (3 * u - 2) * (13 + 6 * u - 18 * u**2)
relation = 27 * u**2 * (u - 1) + 4 * t**3


def remainder(expr):
    num, _ = S.cancel(expr).as_numer_denom()
    return S.rem(num, relation, t)


substitution = {x: t * q1, y: t * q2, z: t * q3}
for expr, target in zip(M, [t, 0, t * r]):
    require(remainder(expr.subs(substitution, simultaneous=True) - target), "C3 output trajectory")
assert [v.subs({t: 0, u: 1}) for v in [q1, q2, q3]] == [1, 0, r]
assert S.limit(q1, u, S.Rational(2, 3), dir="+") == S.oo
assert q2.subs({t: 1, u: S.Rational(2, 3)}) == S.Rational(2, 3)
assert q3.subs(u, S.Rational(2, 3)) == 0
assert M.subs({x: 1, y: -S.Rational(4, 3), z: 4}) == S.Matrix([1, 0, r])

# Corrupt the trajectory itself, then compare against the unchanged source.
mutated = {x: t * q1, y: t * q2, z: t * (q3 + 1)}
if all(zero(remainder(expr.subs(mutated, simultaneous=True) - target))
       for expr, target in zip(M, [t, 0, t * r])):
    raise AssertionError("mutated C3 trajectory unexpectedly accepted")

print("PASS: plane inverse, Hamiltonians, frozen escape, time-dependent flow; C3 exact algebraic escape and mutation controls")
