#!/usr/bin/env python3
"""Bounded exact checks; the Laurent-functional proof requires separate review."""

import json
import sympy as sp

x, y, t, z = sp.symbols("x y t z")
xb, yb = sp.symbols("xb yb")
p, q, a, b = x + x**3*y, y, x*y, 1 + x**2*y
components = [p, q, a, b]
checks = 0


def equal(left, right):
    global checks
    assert sp.cancel(sp.expand(left - right)) == 0, (left, right)
    checks += 1


def bracket(f, g):
    return sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x)


expected = [3*b-2, x*(2*b-1), x**2*b, -y, -2*a, 1-b]
minors = [bracket(components[i], components[j])
          for i in range(4) for j in range(i+1, 4)]
for got, want in zip(minors, expected):
    equal(got, want)
equal(minors[0] + 3*minors[-1], 1)

# Compute the Gram determinant independently as a two-by-two matrix.
derivatives = sp.Matrix([[sp.diff(f, x), sp.diff(f, y)] for f in components])
formal_conjugate = lambda expr: expr.xreplace({x: xb, y: yb})
gram = derivatives.applyfunc(formal_conjugate).T * derivatives
determinant = sp.expand(gram.det())
equal(determinant, sum(m*formal_conjugate(m) for m in minors))
equal(determinant.subs({x: 0, y: 0, xb: 0, yb: 0}), 1)
equal(determinant.subs({x: 1, y: 0, xb: 1, yb: 0}), 3)

chart = {x: 1/t, y: t**2*(t*z-1)}
for f, want in zip(components, [z, t**2*(t*z-1), t*(t*z-1), t*z]):
    equal(f.subs(chart, simultaneous=True), want)
source_chart = sp.Matrix([chart[x], chart[y]])
equal(source_chart.jacobian([t, z]).det(), -t)
equal(b-x*a, 1)

# The local source radial moment is r^(3-2*s); integrable iff exponent>-1.
finite_exponents, divergent_exponents = [0, sp.Rational(1, 2), 1], [2, 3, 4]
for exponent in finite_exponents:
    assert 3-2*exponent > -1
    checks += 1
for exponent in divergent_exponents:
    assert 3-2*exponent <= -1
    checks += 1

# Check the square-completion constant in the independent y integration.
X, U, V = sp.symbols("X U V", positive=True, real=True)
equal((1+X**6)*(U+X**4/(1+X**6))**2
      +(1+X**6)*V**2 + X**2/(1+X**6),
      (X+X**3*U)**2 + X**6*V**2 + U**2 + V**2)

print(json.dumps({"status": "PASS", "exact_checks": checks,
                  "analytic_proof_certified": False, "JC2_proved": False}))
