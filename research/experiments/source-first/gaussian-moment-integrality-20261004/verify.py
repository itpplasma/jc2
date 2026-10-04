#!/usr/bin/env python3
"""Exact hostile and positive controls; no universal numerical integration."""
import json
import sympy as s

x, y, z, t, v = s.symbols('x y z t v')


def jac2(p, q, variables=(x, y)):
    return s.factor(s.Matrix([p, q]).jacobian(variables).det())


summary = {}
for m, k in [(2, 2), (5, 3), (11, 7)]:
    a = x + y**m
    p, q = a, y + a**k
    r, u = s.symbols('r u')
    gy, gx = u-r**k, r-(u-r**k)**m
    assert jac2(p, q) == 1
    # Simultaneous substitutions are essential for both compositions.
    assert s.simplify(gx.subs({r: p, u: q}, simultaneous=True)-x) == 0
    assert s.simplify(gy.subs({r: p, u: q}, simultaneous=True)-y) == 0
    assert s.simplify(p.subs({x: gx, y: gy}, simultaneous=True)-r) == 0
    assert s.simplify(q.subs({x: gx, y: gy}, simultaneous=True)-u) == 0
summary['automorphism_compositions'] = 3

for n in [2, 3, 7, 19]:
    p, q = x**(-n), -x**(n+1)*y/n
    assert jac2(p, q) == 1
    xt, yt = 1/t, -n*v*t**(n+1)
    assert jac2(xt, yt, (t, v)) == n*t**(n-1)
    assert s.simplify(p.subs({x: xt, y: yt}, simultaneous=True)-t**n) == 0
    assert s.simplify(q.subs({x: xt, y: yt}, simultaneous=True)-v) == 0
    f = t**(1-n)
    df = s.diff(f, t)/(n*t**(n-1))
    assert s.simplify(df-(1-n)*t**(1-2*n)/n) == 0
    # The radial oracle integrates r**beta independently of the pole rule.
    for j in [0, n-1, n, n+1]:
        beta = 2*(n-1)-2*j+1
        converges_at_zero = beta > -1
        assert converges_at_zero == (j < n)
    # Mutation: a nonconstant source determinant must be rejected.
    assert jac2(p, -x**(n+2)*y/n) == x
summary['Laurent_controls'] = 4
summary['radial_boundary_checks'] = 16
summary['nonconstant_J_mutations'] = 4

# The higher-dimensional source is checked directly, without trusting a label.
h = 1+x*y
a = h**3*z+y**2*h*(4+3*x*y)
b = y+3*x*h**2*z+3*x*y**2*(4+3*x*y)
c = 2*x-3*x**2*y-x**3*z
assert s.factor(s.Matrix([a, b, c]).jacobian((x, y, z)).det()) == -2
points = [(0, 0, -s.Rational(1, 4)),
          (1, -s.Rational(3, 2), s.Rational(13, 2)),
          (-1, s.Rational(3, 2), s.Rational(13, 2))]
for point in points:
    image = tuple(s.expand(f).subs(dict(zip((x, y, z), point)))
                  for f in (a, b, c))
    assert image == (-s.Rational(1, 4), 0, 0)
summary['three_dimensional_determinant'] = -2
summary['distinct_exact_collision_points'] = len(points)

print(json.dumps(summary, indent=2))
