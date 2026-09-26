#!/usr/bin/env python3
"""Exact arithmetic oracle for the two scoped collision controls.

Coefficient field Q, source coordinates (x,y), second source (u,v),
target (X,Y), and escaping parameter s. No finite cutoff is used.
All divisions below occur only in Q(b,s), with s explicitly nonzero.
"""
import sympy as S

x, y, u, v, X, Y, s, t, b, w = S.symbols("x y u v X Y s t b w")


def at(pair, point):
    return tuple(S.expand(f.subs({x: point[0], y: point[1]})) for f in pair)


def same_image(pair, p, q):
    return p != q and at(pair, p) == at(pair, q)


def unit_ideal(gens, variables):
    basis = S.groebner(gens, *variables, order="lex", domain=S.QQ)
    return list(basis) == [S.Integer(1)]


H = (x, y**2)
G = (x, x*y**2+y)
JG = S.det(S.Matrix(G).jacobian([x, y]))
assert JG == 2*x*y+1
assert at(G, (0, t)) == (0, t)
assert JG.subs(x, 0) == 1
assert S.Matrix(G).jacobian([x, y]).subs({x: 0, y: t}) == S.Matrix([[1, 0], [t**2, 1]])
assert S.discriminant(X*y**2+y-Y, y) == 1+4*X*Y

# Independent target equality minus its stated factorization.
second_difference = G[1].subs(y, v)-G[1]
assert S.expand(second_difference-(v-y)*(x*(v+y)+1)) == 0

# All b are symbolic: this proves the displayed identity uniformly.
escaped = tuple(S.cancel(f.subs({x: b*s**2-s, y: 1/s})) for f in G)
assert escaped == (b*s**2-s, b)
assert tuple(S.limit(f, s, 0) for f in escaped) == (0, b)

# The off-diagonal closures really miss the marked source products.
assert unit_ideal([u-x, v+y, y-1, v-1], [x, y, u, v])
assert unit_ideal([u-x, x*(v+y)+1, x, u], [x, y, u, v])

# Source normalization charts: target equality plus distinct source
# coordinate is inconsistent for the fixed line in either control.
assert unit_ideal([s-t, w*(s-t)-1], [s, t, w])
assert unit_ideal([s-t, -1], [s, t, w])

# Positive control: G has actual distinct unramified source points
# in the same fiber, away from its nonproper line.
assert same_image(G, (S.Integer(1), S.Integer(0)), (S.Integer(1), S.Integer(-1)))
assert JG.subs({x: 1, y: 0}) == 1
assert JG.subs({x: 1, y: -1}) == -1
assert not same_image(G, (S.Integer(0), S.Integer(0)), (S.Integer(0), S.Integer(1)))
assert same_image(H, (S.Integer(0), S.Integer(1)), (S.Integer(0), S.Integer(-1)))

# Deliberate mutation: replacing +y by +y^2 destroys the marked-line
# injectivity, and the same behavioral oracle detects the collision.
G_mutated = (x, x*y**2+y**2)
assert same_image(G_mutated, (S.Integer(0), S.Integer(1)), (S.Integer(0), S.Integer(-1)))

# The off-diagonal closure reaches the diagonal precisely where JG=0.
assert (x*(v+y)+1).subs(v, y) == JG
assert JG.subs({x: 1, y: -S.Rational(1, 2)}) == 0

print("PASS: exact degree discriminant and Jacobian identities")
print("PASS: symbolic escaping family for every target point (0,b)")
print("PASS: two negative marked-product intersections")
print("PASS: source-point charts, positive and deliberately mutated controls")
print("PASS: off-diagonal closure / critical-diagonal identity")
print("Scope: arithmetic certificates; the universal mathematical claims are proved in result.md")
