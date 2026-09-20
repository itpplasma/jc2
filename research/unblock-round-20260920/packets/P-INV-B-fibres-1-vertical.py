#!/usr/bin/env python3
"""Negative control for Theorem B, alternative (2): a vertical line INSIDE
the non-properness set.

F_2 = (x, x*y^2 + y) is quasi-finite with J = 2xy+1 (NOT Keller).  We show
exactly:  mu = 2;  S_F = {u = 0};  the fibre {P=0} = {x=0} is a single A^1
with deg(Q|) = 1, so n = 1 = mu - 1.  This realises the alternative that the
Keller hypothesis (through Chau's parametrisation theorem) must exclude, and
shows it cannot be excluded by fibre topology alone.
"""
import sympy as sp

x, y, u, v, eps = sp.symbols('x y u v eps')

P, Q = x, x*y**2 + y
Jm = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
print("sympy", sp.__version__)
print("F = (P,Q) = (%s, %s)   J = %s   constant: %s" % (P, Q, Jm, Jm.is_number))
print()

print("-- generic fibre cardinality mu --")
for (a, b) in [(1, 1), (2, -3), (sp.Rational(1, 5), 7), (-4, 2)]:
    sols = sp.solve([P - a, Q - b], [x, y], dict=True)
    print("   F^-1(%s,%s) = %s   (#=%d)" % (a, b, sols, len(sols)))
print("   => mu = 2")
print()

print("-- fibres over the line u = 0 --")
for b in [0, 1, -2, sp.Rational(5, 3)]:
    sols = sp.solve([P - 0, Q - b], [x, y], dict=True)
    print("   F^-1(0,%s) = %s   (#=%d)" % (b, sols, len(sols)))
print("   => |F^-1(t)| = 1 = mu - 1 for every t on {u=0}: the whole line")
print("      lies in the non-properness set S_F.")
print()

print("-- explicit escaping branch over (0,d): the second root of x*y^2+y=d --")
d = sp.Symbol('d')
roots = sp.solve(sp.Eq(eps*y**2 + y, d), y)
for rt in roots:
    lim = sp.limit(rt, eps, 0)
    print("   y(eps) =", sp.simplify(rt), "   -> limit eps->0 :", lim)
print("   one root stays finite (y -> d), the other escapes (y ~ -1/eps):")
print("   so for every d there is a sequence going to infinity with")
print("   P -> 0 and Q -> d.  Hence S_F = {u = 0}, a VERTICAL line, and")
print("   P is CONSTANT on this component of S_F.")
print()

print("-- the fibre {P=0} itself --")
print("   {P=0} = {x=0}, parametrised t -> (0,t): irreducible, iso A^1")
q0 = sp.expand(Q.subs(x, 0))
print("   Q|_{x=0} =", q0, "  deg =", sp.Poly(q0, y).degree())
print("   so n = 1 component, all iso A^1, deg(Q|_C) = 1, E_C = 0,")
print("   yet mu = 2 != n.  Theorem B(iii) alternative (2) is realised.")
print()

print("-- CONTRAST: same shape, constant Jacobian --")
P2, Q2 = x, y + x**3
J2 = sp.expand(sp.diff(P2, x)*sp.diff(Q2, y) - sp.diff(P2, y)*sp.diff(Q2, x))
print("   F = (%s, %s)  J = %s" % (P2, Q2, J2))
for (a, b) in [(0, 0), (0, 5), (3, -1)]:
    sols = sp.solve([P2 - a, Q2 - b], [x, y], dict=True)
    print("   F^-1(%s,%s) = %s   (#=%d)" % (a, b, sols, len(sols)))
print("   => mu = 1 = n everywhere, S_F empty.")
