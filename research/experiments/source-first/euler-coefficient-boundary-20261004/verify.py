#!/usr/bin/env python3
"""Exact controls; the universal argument is in result.md, not this sample."""

import sympy as sp

x, y, a, p, q, U, V, t, z = sp.symbols("x y a p q U V t z")
checks = 0


def equal(left, right):
    global checks
    assert sp.cancel(left - right) == 0
    checks += 1


def jac(f, g, xx=x, yy=y):
    return sp.diff(f, xx) * sp.diff(g, yy) - sp.diff(f, yy) * sp.diff(g, xx)


for m, k in ((2, 2), (2, 3), (3, 2), (4, 3), (2, 7)):
    r, s = 2, 3
    c, N = s - k * r, k * (m - 1)
    P, Q = x + y**m, y + (x + y**m)**k
    inverse = {x: p - (q - p**k)**m, y: q - p**k}
    equal(P.subs(inverse, simultaneous=True), p)
    equal(Q.subs(inverse, simultaneous=True), q)
    equal(inverse[x].subs({p: P, q: Q}, simultaneous=True), x)
    equal(inverse[y].subs({p: P, q: Q}, simultaneous=True), y)
    equal(jac(P, Q), 1)

    # Derive the field directly from the original polynomial Keller frame.
    u = r * P * sp.diff(Q, y) - s * Q * sp.diff(P, y)
    v = -r * P * sp.diff(Q, x) + s * Q * sp.diff(P, x)
    equal(v, s * y + c * P**k)
    equal(u, r * P - m * y ** (m - 1) * v)
    equal(sp.diff(u, x) + sp.diff(v, y), r + s)
    expected_jac = r*s + m*(m-1)*c*k*P**(k-1)*y**(m-2)*v
    equal(jac(u, v), expected_jac)

    rec_a = (U + m * V * y**(m-1)) / r
    G = s*y + c*rec_a**k - V
    assert sp.Poly(G, y).degree() == N
    equal(G.subs(V, 0), s*y + c*(U/r)**k)
    ua, va = u.subs(x, a-y**m), v.subs(x, a-y**m)
    equal(va.subs(a, rec_a) - V, G)
    # On the fiber the discrepancy is a multiple of its defining equation.
    equal((ua-U).subs(a, rec_a), -m*y**(m-1)*G)
    fiber_jac = jac(ua, va, a, y).subs(a, rec_a)
    equal(fiber_jac - r*sp.diff(G, y), m*(m-1)*c*k*rec_a**(k-1)*y**(m-2)*G)

    h = sp.Rational(-c, s)
    d = sp.Rational(r, m*s) / h**(m-1)
    arc_y = h*t**(-k) + d*t**(N-1)
    arc = {a: 1/t, y: arc_y}
    equal(va.subs(arc, simultaneous=True), s*d*t**(N-1))
    equal(ua.subs(arc, simultaneous=True), r/t*(1-(1+d/h*t**(k*m-1))**(m-1)))
    equal(G.subs({U: 0, V: t**(N-1), y: t**(-k)*z}, simultaneous=True)*t**k,
          s*z+c*sp.Rational(m, r)**k*z**N-t**(k*m-1))
    equal(s + N*c*sp.Rational(m, r)**k*(-s/(c*sp.Rational(m, r)**k)), -s*(N-1))

# Quadratic fiber: check both roots and their residues from the actual field.
P, Q = x+y**2, y+(x+y**2)**2
u, v = 2*P*sp.diff(Q, y)-3*Q*sp.diff(P, y), -2*P*sp.diff(Q, x)+3*Q*sp.diff(P, x)
arc = {x: 1/t-(1/(3*t**2)+t)**2, y: 1/(3*t**2)+t}
equal(u.subs(arc, simultaneous=True), -6*t**2)
equal(v.subs(arc, simultaneous=True), 3*t)
rad = sp.sqrt(9-4*V**3)
roots = [(3+rad)/(2*V**2), (3-rad)/(2*V**2)]
G = 3*y-V**2*y**2-V
residues = []
for root in roots:
    equal(G.subs(y, root), 0)
    point = {x: V*root-root**2, y: root}
    actual_jac = sp.simplify(jac(u, v).subs(point, simultaneous=True))
    equal(actual_jac, 2*sp.diff(G, y).subs(y, root))
    residues.append(1/actual_jac)
equal(sum(residues), 0)
equal(sp.limit(residues[0], V, 0), -sp.Rational(1, 6))
equal(sp.limit(residues[1], V, 0), sp.Rational(1, 6))

# Resonant positive control and a deliberately wrong cancellation coefficient.
res_u, res_v = 2*(x+y**2)-8*y**2, 4*y
equal(jac(res_u, res_v), 8)
equal(res_u.subs({x: U/2+3*(V/4)**2, y: V/4}, simultaneous=True), U)
equal(res_v.subs(y, V/4), V)
bad_arc = {x: 1/t-(1/(3*t**2)+2*t)**2, y: 1/(3*t**2)+2*t}
equal(sp.limit(t*u.subs(bad_arc, simultaneous=True), t, 0), -2)
print(f"PASS: {checks} exact identities; five nonresonant degrees, resonance, mutation.")
