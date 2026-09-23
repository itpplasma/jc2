#!/usr/bin/env python3
"""Independent exact local checks for Theorem R's differential formulas."""
import sympy as s

t, B, u, z, w, q = s.symbols("t B u z w q")
m, r, degree = s.symbols("m r degree", integer=True, positive=True)

def wedge_coefficient(f, g, a, b):
    return s.factor(s.diff(f, a) * s.diff(g, b) - s.diff(f, b) * s.diff(g, a))

# The birational monomial chart has source volume -dt wedge dB/B.
x = B / t**m
y = t**(m + 1) / B
assert wedge_coefficient(x, y, t, B) == -1 / B

# A unit-form base point: after u=t*z, the exceptional curve maps to an
# affine line, and the target transverse parameter has order two.
P = u / t
Q = t**2 / 2
assert wedge_coefficient(P, Q, t, u) == -1
assert s.simplify(P.subs(u, t * z) - z) == 0
assert s.simplify(Q.subs(u, t * z) - t**2 / 2) == 0
assert wedge_coefficient(P.subs(u, t * z), Q.subs(u, t * z), t, z) == -t
assert s.factor(s.diff(Q.subs(u, t * z), t)) == t

# Generic finite affine ramification z=q^e, w=w has form order e-1.
e = s.symbols("e", integer=True, positive=True)
assert wedge_coefficient(q**e, w, q, w) == e * q**(e - 1)

# Near target infinity, affine coordinates are X=1/z, Y=w/z, so
# dX wedge dY has a triple pole. Pulling z=q^e gives order -2e-1.
X = 1 / z
Y = w / z
omega = wedge_coefficient(X, Y, z, w)
assert omega == -z**-3
pulled = s.factor(omega.subs(z, q**e) * e * q**(e - 1))
assert pulled == -e * q**(-2 * e - 1)

# Leading Keller coefficient: only the t^(-r-s-1) layer contributes.
a, b = s.Function("a")(B), s.Function("b")(B)
A = t**(-r) * a
C = t**(-degree) * b
J = s.expand(wedge_coefficient(A, C, t, B))
assert s.simplify(J * t**(r + degree + 1) -
                  (degree * s.diff(a, B) * b - r * a * s.diff(b, B))) == 0

print("PASS: toric volume, unit base-point blowup, affine ramification, infinity order, leading Jacobian layer")
