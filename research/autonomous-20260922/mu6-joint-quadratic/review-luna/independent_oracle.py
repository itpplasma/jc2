#!/usr/bin/env python3
"""Standalone arithmetic controls for the frozen joint-quadratic candidate.

This script does not import the candidate or the RED-mu6 packet.  It checks
the old finite quadratic control, the one-place/different-centre toy control,
and the C* mutation with a positive-dimensional translated fibre.  The
symbolic checks are deliberately limited to the stated control data; they do
not certify any universal theorem or Keller-source adapter.
"""

import sympy as sp


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("PASS", message)


x, y, V, z, s, a, b = sp.symbols("x y V z s a b")


# Positive old (6,9)+(2,3) quadratic control.
rho = 1 / sp.sqrt(3)
k = 8 * rho**3
P = lambda q: q**3 - 2 * q
Vxy = y**2 - 4 * x**3 + 4 * x
f = x - P(Vxy)
g = Vxy - k

# Parametric old control: C1 has degrees (6,9), with V=t^2, and C2 is a
# nodal (2,3) cubic.  These checks are independent of the source packet.
t = sp.symbols("t")
u = sp.symbols("u")
h = 2 * u**4 - 6 * u**2 + 3
p = sp.expand(P(t**2))
q = sp.expand(t * h.subs(u, t**2))
check(sp.Poly(p, t).degree() == 6 and sp.Poly(q, t).degree() == 9,
      "positive control C1 parametrization has degrees (6,9)")
check(sp.expand(Vxy.subs({x: p, y: q}) - t**2) == 0,
      "positive control C1 parametrization has V=t^2")
check(sp.expand(f.subs({x: p, y: q})) == 0,
      "positive control C1 parametrization lies on f=0")
check(sp.discriminant(h, u) != 0 and h.subs(u, 0) != 0,
      "positive control C1 node factor has four simple nonzero roots")

xs = s**2 - 2 * rho
ys = 2 * s**3 - 6 * rho * s
check(sp.Poly(xs, s).degree() == 2 and sp.Poly(ys, s).degree() == 3,
      "positive control C2 normalization has degrees (2,3)")
check(sp.expand(g.subs({x: xs, y: ys})) == 0,
      "positive control C2 parametrization lies on g=0")
check(sp.simplify(g.subs({x: rho, y: 0})) == 0 and
      sp.simplify(sp.diff(g, x).subs({x: rho, y: 0})) == 0 and
      sp.simplify(sp.diff(g, y).subs({x: rho, y: 0})) == 0,
      "positive control C2 has the stated finite node")

# The cubic P has two nonzero simple critical points, producing the two
# vertical bitangent members used by the source control.
for u0 in sp.solve(sp.diff(P(u), u), u):
    roots = [sp.sqrt(u0), -sp.sqrt(u0)]
    contact = sp.expand(p - P(u0))
    check(all(sp.simplify(contact.subs(t, r)) == 0 for r in roots),
          f"positive control bitangent value u0={u0}")
    check(all(sp.simplify(sp.diff(contact, t).subs(t, r)) == 0 for r in roots),
          f"positive control bitangent first derivatives u0={u0}")
    check(all(sp.simplify(sp.diff(contact, t, 2).subs(t, r)) != 0 for r in roots),
          f"positive control bitangent contact exactly two u0={u0}")

# The target algebra is C[f,g,y] modulo one monic quadratic relation, with
# V=g+k and x=f+P(g+k).  Verify the two substitutions exactly.
F, G = sp.symbols("F G")
Rfg = sp.expand((G + k) + 4 * (F + P(G + k))**3 - 4 * (F + P(G + k)))
R = sp.expand((g + k) + 4 * (f + P(g + k))**3 - 4 * (f + P(g + k)))
check(sp.expand(R - y**2) == 0,
      "positive control has monic quadratic relation y^2=R(f,g)")
check(sp.expand(Vxy.subs({x: f + P(g + k), y: y}) - (g + k)) == 0,
      "positive control recovers V=g+k")

# Fixed-line restrictions quoted by the candidate.
f_fixed = sp.expand(f.subs(y, 0))
g_fixed = sp.expand(g.subs(y, 0))
check(sp.factor(f_fixed) == x * (8 * x**4 - 12 * x**2 + 3)**2,
      "positive control b1 fixed-line factorization")
check(sp.factor(g_fixed, extension=sp.sqrt(3)) ==
      -4 * (x - rho)**2 * (x + 2 * rho),
      "positive control b2 fixed-line factorization")

# The origin fibre is two distinct reduced transverse points.  Elimination by
# g=0 and f=0 leaves x=P(k), y^2=rad; its Jacobian is 2y at those points.
px = sp.simplify(P(k))
rad = sp.simplify(k + 4 * px**3 - 4 * px)
check(rad != 0, "positive control origin fibre has two distinct points")
Jfg = sp.det(sp.Matrix([[sp.diff(f, x), sp.diff(f, y)],
                        [sp.diff(g, x), sp.diff(g, y)]]))
check(sp.simplify(Jfg - 2 * y) == 0,
      "positive control Jacobian determinant is 2y")
check(sp.simplify(Jfg.subs({x: px, y: 0})) == 0,
      "positive control branch locus is y=0")

# The same positive control has length two in every translated fibre: after
# substituting g=b, f=a, the quotient is C[y]/(y^2-R(a,b)).  A few exact
# specializations cover reduced and nonreduced fibres.
R_ab = sp.expand(Rfg.subs({F: a, G: b}))
check(sp.Poly(R_ab, y).degree() == 0,
      "positive control translated fibre relation is scalar")
for av, bv in [(0, 0), (1, 0), (0, 1), (2, -3)]:
    check(sp.Poly(y**2 - R_ab.subs({a: av, b: bv}), y).degree() == 2,
          f"positive control translated fibre has length two at ({av},{bv})")

# A minimal different-centre one-place control: y=0 and y-x^2=0 meet with
# length 2, and every translate has quotient C[x]/(x^2-(a-b)).
f_toy = y
g_toy = y - x**2
for av, bv in [(0, 0), (2, -1), (-3, 5)]:
    rel = sp.expand((g_toy - bv).subs(y, av))
    check(sp.Poly(rel, x).degree() == 2,
          f"different-centre one-place toy translated fibre has length two at ({av},{bv})")

# Negative mutation from the candidate.  The zero fibre is length two, but
# the second curve is C* with x=1+s^-2, y=s and a translated fibre is the
# whole line x=1 over the value (1,-1).
m1 = x
m2 = (x - 1) * y**2 - 1
zero_quotient = sp.Poly(m2.subs(x, 0), y)
check(zero_quotient.degree() == 2,
      "negative mutation special intersection has length two")
check(sp.expand(m2.subs({x: 1 + s**(-2), y: s})) == 0,
      "negative mutation has escaping C* parametrization")
check(sp.expand(m2.subs(x, 1)) == -1,
      "negative mutation fibre over (1,-1) contains the whole line x=1")
# The coordinate-ring parametrization is C[s,s^-1]: s=y and s^-1=(x-1)y.
check(sp.expand(((x - 1) * y).subs({x: 1 + s**(-2), y: s}) - s**(-1)) == 0,
      "negative mutation normalization is C* rather than C[t]")
hom = sp.expand((x - z) * y**2 - z**3)
check(sp.factor(hom.subs(z, 0)) == x * y**2,
      "negative mutation projective closure has two infinity support points")

print("PASS standalone joint-quadratic control oracle")
