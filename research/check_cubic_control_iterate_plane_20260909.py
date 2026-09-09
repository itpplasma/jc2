#!/usr/bin/env python3
"""Exact small-field replay; no expanded F^2 or F^3 polynomial is formed.

Run with /Users/ert/proj/proof-dependencies/audit-venv/bin/python.
Requires SymPy. The geometric no-escape argument is in the companion note.
"""
import sympy as s

x, y, z, t, a, b, c = s.symbols("x y z t a b c")
half = s.Rational(1, 2)
h = 1 + x*y
F = s.Matrix([
    h**3*z + y**2*h*(4 + 3*x*y),
    y + 3*x*h**2*z + 3*x*y**2*(4 + 3*x*y),
    2*x - 3*x**2*y - x**3*z,
])

def evaluate_F(point):
    return F.subs(dict(zip((x, y, z), point)), simultaneous=True)

assert s.expand(F.jacobian((x, y, z)).det()) == -2
p = s.Matrix([1, -3*half, 9*half])
r0 = s.Matrix([0, -3*half, 2])
q = s.Matrix([11, -3*half, 0])
assert evaluate_F(p) == r0
assert evaluate_F(r0) == q

g = c*t**3 - 2*t**2 + b*t - 2*a
gp = s.diff(g, t)
L = 2*t*gp - gp**2 + 6
H = s.Poly(s.cancel(-s.resultant(g, L, t)/(4*c**3)), a, b, c)
assert H.domain == s.ZZ
assert s.total_degree(H.as_expr()) == 7

# The plane relation, in the cubic inverse field, is exactly L=0.
X = 2/gp
Y = t - gp/2
assert s.cancel(gp*(2*Y + 3*X) - L) == 0

quadratic = s.Poly(4*t**2 + 3*t + 44, t, domain=s.QQ)
assert s.discriminant(quadratic.as_expr(), t) == -695

def reduce_QQ(expr):
    return s.Poly(s.expand(expr), t, domain=s.QQ).rem(quadratic)

def mod7(poly):
    coeffs = {
        powers: int(value.p) * pow(int(value.q), -1, 7) % 7
        for powers, value in poly.terms()
    }
    return s.Poly.from_dict(coeffs, t, modulus=7)

r = s.Matrix([(32*t + 12)/695,
              3*t + s.Rational(3, 4),
              -s.Rational(9, 4)*t - s.Rational(4531, 16)])
for value in evaluate_F(r) - q:
    assert reduce_QQ(value).is_zero
assert not reduce_QQ(r[0]).is_zero
assert not reduce_QQ(r[2]).is_zero

parameters = dict(zip((a, b, c), r))
Hrem = reduce_QQ(H.as_expr().subs(parameters, simultaneous=True))
assert Hrem.as_expr() == s.Rational(27, 11386880) * (
    94253702172812*t + 457718839611065)
assert mod7(Hrem).as_expr() == 3
assert H.as_expr().subs({a: 0, b: -3*half, c: 2}) == 0

Delta = 4*b**2 - 4*c*b**3 - 64*a + 72*a*b*c - 108*a**2*c**2
assert s.discriminant(g, t) == Delta
Drem = reduce_QQ(Delta.subs(parameters, simultaneous=True))
assert Drem.as_expr() == (46067684487 - 57819867788*t)/177920
assert mod7(Drem).as_expr() == 3*t - 1
assert s.gcd(Drem, quadratic).degree() == 0
assert s.gcd(s.Poly(r[2], t, domain=s.QQ), quadratic).degree() == 0
assert Delta.subs({a: 0, b: -3*half, c: 2}) == 36

inner = [s.Matrix([-s.Rational(4, 3), s.Rational(3, 4), s.Rational(117, 32)]),
         s.Matrix([s.Rational(1, 3), -3*half, -45*half]), p]
for point in inner:
    assert evaluate_F(point) == r0
assert [3*point[0] + 2*point[1] for point in inner] == [-5*half, -2, 0]

print("PASS: J(F)=-2; p -> r0 -> q; exact outer quadratic fibre.")
print("PASS: H excludes both quadratic outer sheets; only p lies in Pi above r0.")
print("PASS: c and cubic discriminant are nonzero on both other outer sheets.")
print("Thus all nine ambient F^2 sheets are retained; geometric degree argument is in the note.")
