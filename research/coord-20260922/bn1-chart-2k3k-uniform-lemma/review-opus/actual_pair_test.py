"""Behavioural test of Thm C1 on an actual polynomial pair (reviewed quadratic-field
control, research/autonomous-20260923/row8c-g44-bracketx-consumer-low/control.json):
p = x*y*a(x*y^3), q = x*b(x*y^3), [p,q] = -x, degrees (22,33), tops a5 x^6y^16, b8 x^9y^24,
i.e. S = x^3 y^8 (k=11, e=3, N=1, m=8: shape X1).  C1 predicts deg R* = k+3 = 14 and
top(R*) = (c/k) L S with J(S,L) = k x S, i.e. L = -(11/13) x^2 y, top = -(c/13) x^5 y^9."""
import json, sympy as sp
d = json.load(open('/home/ert/proj/jc2/research/autonomous-20260923/row8c-g44-bracketx-consumer-low/control.json'))
r, x, y, z = sp.symbols('r x y z')
fp = sp.Poly(sp.sympify(d['field_polynomial']), r)
red = lambda e: sp.rem(sp.Poly(sp.expand(e), r), fp).as_expr()
a = [sp.sympify(t) for t in d['a']]; b = [sp.sympify(t) for t in d['b']]
az = sum(ai*z**i for i, ai in enumerate(a)); bz = sum(bi*z**i for i, bi in enumerate(b))
p = sp.expand((x*y*az).subs(z, x*y**3)); q = sp.expand((x*bz).subs(z, x*y**3))
Jpq = sp.expand(sp.diff(p, x)*sp.diff(q, y) - sp.diff(p, y)*sp.diff(q, x))
Jred = sp.Poly(Jpq, x, y); Jred = sum(red(cf)*x**i*y**j for (i, j), cf in Jred.terms())
print("bracket [p,q] reduced mod field poly:", sp.simplify(Jred))
a5, b8 = a[5], b[8]
# F(z) = b(z)^2/b8^2 - z a(z)^3/a5^3 ;  R = B^2 - A^3 = x^2 F(x y^3) with A=p/a5, B=q/b8
# work with G = a5^3 b8^2 F = a5^3 b(z)^2 - b8^2 z a(z)^3 to avoid inverses
G = sp.Poly(sp.expand(a5**3*bz**2 - b8**2*z*az**3), z)
Gc = [red(cf) for cf in reversed(G.all_coeffs())]   # Gc[j] = coeff of z^j
nz = [j for j, cf in enumerate(Gc) if sp.simplify(cf) != 0]
print("nonzero z-degrees of a5^3 b8^2 F:", nz)
jmax = max(nz); print("deg R = 2+4*deg F =", 2 + 4*jmax, "(C1 predicts 14)")
# c for (A,B): J(A,B) = -x/(a5 b8) ; predicted top coeff of R (x^5 y^9) = -c/13 = 1/(13 a5 b8)
# i.e. predicted G_3 = a5^3 b8^2 /(13 a5 b8) = a5^2 b8 / 13
pred = red(a5**2*b8/13)
print("G_3 actual - predicted (reduced):", sp.simplify(red(Gc[3] - pred)))
print("mutated control: predicted with 11 in place of 13 differs:",
      sp.simplify(red(Gc[3] - red(a5**2*b8/11))) != 0)
