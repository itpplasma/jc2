#!/usr/bin/env python3
"""Exact symbolic audit of the (4,5) quartic profile control."""

import sympy as sp

t, x, y = sp.symbols("t x y")
s, lam = sp.symbols("s lam")
p = t**4 - 2*t**2
q = t**5
A = 10*x**2 + 40*x + 32
F = sp.factor(sp.resultant(p - x, q - y, t))
expected = y**4 - A*y**2 - x**5
assert sp.expand(F - expected) == 0

disc = sp.factor(sp.discriminant(F, y))
assert sp.expand(disc + 256*x**5*(x + 1)**2*(x**2 + 12*x + 16)**4) == 0

Fx, Fy = sp.diff(F, x), sp.diff(F, y)
assert sp.expand(Fx + sp.diff(A, x)*y**2 + 5*x**4) == 0
assert sp.expand(Fy - 2*y*(2*y**2 - A)) == 0

# At the nonzero singular points, y^2=A/2 and the singular x-values are
# exactly the two roots of G. These reductions are polynomial identities
# modulo G, not a floating-point root search.
G = x**2 + 12*x + 16
node_y2 = -8*(5*x + 8)
assert sp.rem(A/2 - node_y2, G, x) == 0
assert sp.rem(node_y2**2 - A*node_y2 - x**5, G, x) == 0
assert sp.rem(-sp.diff(A, x)*node_y2 - 5*x**4, G, x) == 0
assert sp.rem(2*node_y2 - A, G, x) == 0
Hdet = -4*node_y2*(40*node_y2 + 40*x**3 + sp.diff(A, x)**2)
assert sp.factor(sp.rem(Hdet + 10240*(47*x + 72), G, x)) == 0
assert sp.gcd(G, 47*x + 72) == 1

# The parameter map has function-field degree one: [C(t):C(p)] divides 4,
# and [C(t):C(q)] divides 5, so C(p,q)=C(t).
assert sp.gcd(4, 5) == 1

# On the non-diagonal component of p(t)=p(z), put s=t+z and
# t^2+z^2=2. The divided q_lambda difference reduces exactly to one quarter
# of the contact polynomial. At lambda=0 its roots are all simple.
z = s - t
q_lam = lambda a: a**5 + lam*a**2
divided_q = sp.cancel((q_lam(t) - q_lam(z)) / (t - z))
pair_relation = t**2 + z**2 - 2
contact_remainder = sp.factor(sp.rem(sp.together(divided_q).as_numer_denom()[0], pair_relation, t))
contact_denominator = sp.factor(sp.rem(sp.together(divided_q).as_numer_denom()[1], pair_relation, t))
contact = -s**4 + 8*s**2 + 4 + 4*lam*s
assert sp.factor(contact_remainder - contact_denominator*contact/4) == 0
assert sp.discriminant(contact.subs(lam, 0), s) == -409600
assert sp.gcd(contact.subs(lam, 0), sp.diff(contact, s).subs(lam, 0)) == 1

print("F =", F)
print("disc_y(F) =", disc)
print("projection-critical values: 0, -1, roots of", G)
print("nonzero singular fibres: x roots of G; y^2 =", node_y2)
print("node Hessian determinant mod G =", sp.factor(sp.rem(Hdet, G, x)))
print("contact polynomial =", contact)
print("contact discriminant at lambda=0 =", sp.discriminant(contact.subs(lam, 0), s))
print("all exact polynomial assertions passed")
