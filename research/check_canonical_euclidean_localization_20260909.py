import sympy as s

x, y = s.symbols('x y')
P = x + s.Rational(2, 3) * x**3 / y**3
Q = y + x**2 / y**2
px, py = s.diff(P, x), s.diff(P, y)
qx, qy = s.diff(Q, x), s.diff(Q, y)
K = s.QQ.frac_field(y)
a_poly, r_poly = s.div(s.Poly(px, x, domain=K), s.Poly(qx, x, domain=K))
a, r = a_poly.as_expr(), r_poly.as_expr()
b = s.cancel(py - a * qy)

assert s.cancel(px*qy - py*qx) == 1
assert (s.degree(P, x), s.degree(Q, x)) == (3, 2)
assert s.cancel(a - x/y) == 0
assert r == 1 and r_poly.degree() < s.degree(qx, x)
assert s.cancel(b + x/y) == 0
assert s.cancel(r*qy - b*qx) == 1
assert s.cancel(s.diff(a, x)*qy - s.diff(a, y)*qx) == 1/y
assert s.cancel(s.diff(r, y) - s.diff(b, x)) == 1/y
assert s.cancel(s.diff(b, x) - s.diff(r, y)) == -1/y

print('PASS: 9 exact assertions; canonical quotient has nonzero curvature 1/y.')
