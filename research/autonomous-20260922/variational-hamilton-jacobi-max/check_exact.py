"""Exact identities for the scoped variational/Hamilton--Jacobi controls.

Run with .venv/bin/python from the repository root. The universal projection
and compactness statements have proofs in proof.md; this finite replay does
not replace those proofs or an independent review.
"""

import sympy as sp

x, y, r, s, u, v = sp.symbols("x y r s u v")
a = x + y**2
b = y + a**2
P = a + b**2
Q = b
H = (y**3 + 2 * a**3 + b**3) / 3


def zero(expr):
    return sp.expand(expr) == 0


assert zero(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x) - 1)

# Independent inverse formulas obtained by reversing the three shears.
A = r - s**2
Y = s - A**2
X = A - Y**2
assert zero(X.subs({r: P, s: Q}, simultaneous=True) - x)
assert zero(Y.subs({r: P, s: Q}, simultaneous=True) - y)
assert zero(P.subs({x: X, y: Y}, simultaneous=True) - r)
assert zero(Q.subs({x: X, y: Y}, simultaneous=True) - s)

assert zero(sp.diff(H, x) - P * sp.diff(Q, x))
assert zero(sp.diff(H, y) - P * sp.diff(Q, y) + x)
assert not zero(sp.diff(H - a**3 / 3, x) - P * sp.diff(Q, x))

phase = u * (P - r) + v * (Q - s)
assert zero(sp.hessian(phase, (x, y, u, v)).det(method="domain-ge") - 1)

for component, variable, degree, coefficient in (
    (P, x, 6, 4), (P, y, 7, 8), (Q, x, 2, 2), (Q, y, 3, 4)
):
    derivative = sp.Poly(sp.diff(component, variable), x, y)
    assert derivative.total_degree() == degree
    assert derivative.coeff_monomial(y**degree) == coefficient

real_shear_action = ((x + y**2) ** 2 + y**2) / 2
assert sp.hessian(real_shear_action, (x, y)).subs({x: -1, y: 0}) == sp.diag(1, -1)

E1, E2 = x * sp.exp(-y), sp.exp(y)
assert sp.simplify(sp.diff(E1, x) * sp.diff(E2, y) - sp.diff(E1, y) * sp.diff(E2, x)) == 1
assert sp.simplify(E1 * sp.diff(E2, x)) == 0
assert sp.simplify(E1 * sp.diff(E2, y) - x) == 0
assert sp.simplify(E1.subs(y, y + 2 * sp.pi * sp.I) - E1) == 0
assert sp.simplify(E2.subs(y, y + 2 * sp.pi * sp.I) - E2) == 0

print("PASS: exact inverse, graph action, mutation, phase Hessian, mixed derivatives, convexity and entire controls")
