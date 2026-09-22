"""Exact review controls; derive the map from its twist, not its expanded coordinates."""
import sympy as S

x, y, z, al, be, ga, rr, lam, s, t = S.symbols("x y z al be ga rr lam s t")
h = 1 + x*y
stage = 2 - 3*x*y - x*x*z
w = stage*h
p = -3*w*w + 4*w
q = -w**3 + w*w
a = S.cancel((q + stage*w)/(stage*x)**2)
b = S.cancel((p + 2*stage)/(stage*x))
c = S.expand(stage*x)
coordinates = [a, b, c]
assert [S.Poly(f, x, y, z).total_degree() for f in coordinates] == [7, 6, 4]


def jac2(f, g, v1, v2):
    return S.diff(f, v1)*S.diff(g, v2) - S.diff(f, v2)*S.diff(g, v1)


def jac3(fs):
    return S.factor(S.Matrix([[S.diff(f, v) for v in (x, y, z)] for f in fs]).det())


assert jac3(coordinates) == -2
for point in [(0, 0, -S.Rational(1, 4)),
              (1, -S.Rational(3, 2), S.Rational(13, 2)),
              (-1, S.Rational(3, 2), S.Rational(13, 2))]:
    assert tuple(f.subs(dict(zip((x, y, z), point))) for f in coordinates) == (-S.Rational(1, 4), 0, 0)
print("PASS: twist yields polynomial degrees (7,6,4), determinant -2, and three-point collision")

L = al*a + be*b + ga*c
E = S.diff(L, z)
assert jac3([L, b, c]) == -2*al
assert jac3([L, c, a]) == -2*be
assert jac3([L, a, b]) == -2*ga
for M, N, coefficient in [(b, c, al), (c, a, be), (a, b, ga)]:
    Mx, My = S.diff(M, x) - S.diff(M, z)*S.diff(L, x)/E, S.diff(M, y) - S.diff(M, z)*S.diff(L, y)/E
    Nx, Ny = S.diff(N, x) - S.diff(N, z)*S.diff(L, x)/E, S.diff(N, y) - S.diff(N, z)*S.diff(L, y)/E
    assert S.cancel(E*(Mx*Ny - My*Nx)) == -2*coefficient
print("PASS: all three target-coordinate completions give the signed residue dx^dy/E")

root_gamma = al*rr**3 + 3*be*rr**2
vertical_L = S.cancel(L.subs({ga: root_gamma, y: rr - 1/x}, simultaneous=True))
assert vertical_L == (al*rr + 2*be)/x + al*rr**2 + 4*be*rr or S.cancel(vertical_L - ((al*rr + 2*be)/x + al*rr**2 + 4*be*rr)) == 0
assert S.cancel(x*(vertical_L - lam)) == S.expand(al*rr + 2*be + x*(al*rr**2 + 4*be*rr - lam))
special_r = -2*be/al
assert S.cancel(root_gamma.subs(rr, special_r)) == 4*be**3/al**2
assert S.cancel((al*rr**2 + 4*be*rr).subs(rr, special_r)) == -4*be**2/al
assert S.cancel(S.diff(vertical_L.subs(al, 0), x) + 2*be/x**2) == 0
print("PASS: vertical components require al!=0, r=-2be/al, ga=4be^3/al^2, lam=-4be^2/al")

for params, value, expected in [
    ({al: 1, be: 0, ga: 0}, 0, h),
    ({al: 1, be: 0, ga: 0}, 1, S.Integer(1)),
    ({al: 1, be: -1, ga: -4}, -4, h-2*x),
    ({al: 1, be: -1, ga: -4}, -3, S.Integer(1)),
    ({al: 0, be: 1, ga: 0}, 0, S.Integer(1)),
    ({al: 0, be: 1, ga: 3}, 4, S.Integer(1)),
]:
    local_L = S.expand(L.subs(params))
    vertical_gcd = S.Poly(S.gcd(S.diff(local_L, z), local_L.subs(z, 0) - value), x, y).monic().as_expr()
    assert S.expand(vertical_gcd - expected) == 0
    print(f"PASS: coefficient gcd {params}, lambda={value}: {vertical_gcd}")

assert S.expand(c - x*(-x*x*z - 3*x*y + 2)) == 0
assert (2 - 3*x*y - x*x*z).subs(x, 0) == 2
assert S.cancel(c.subs(z, (2*x - 3*x*x*y - lam)/x**3)) == lam
assert a.subs(x, 0) == 4*y*y + z and b.subs(x, 0) == y
assert a.subs({x: 0, y: t, z: s - 4*t*t}, simultaneous=True) == s
assert b.subs({x: 0, y: t, z: s - 4*t*t}, simultaneous=True) == t
U, V = S.Function("U")(s, t), S.Function("V")(s, t)
assert S.expand(jac2(V + 4*U**2, U, s, t) + jac2(U, V, s, t)) == 0
print("PASS: c fibers, disjoint zero-fiber components, plane inverse, and arbitrary-parametrization Jacobian")

# A rational graph parametrization of a nontrivial fiber exists, but it has a pole.
z_graph = S.cancel((1 - a.subs(z, 0))/S.diff(a, z))
assert S.cancel(a.subs(z, z_graph)) == 1
assert S.denom(z_graph) != 1
ell = 1 + s*t
assert S.cancel(jac2(s, ell, s, t)/(s*ell)) == 1/(1+s*t)
assert S.cancel(E.subs({al: 1, be: 0, ga: 0, y: 1-1/x}, simultaneous=True)) == x**3
print("PASS: rational-graph and wrong-root mutations fail the required global regularity/factor")

# The regularity and independence guards have independent countercontrols.
assert S.cancel(jac2(s, t, s, t)/(s*t)) == 1/(s*t)
assert jac2(s, s*s, s, t) == 0
assert S.Poly(s**5, s, modulus=5).diff().is_zero
P, v, W = s, s*s*t, s*s*t*t + S.Rational(4, 27)*t
assert S.expand(P*P*W - v*(v + S.Rational(4, 27))) == 0
assert S.cancel(jac2(P, v, s, t)/P**2) == 1
assert S.cancel(jac2(P, v, s, t)/(P*v)) == 1/(s*t)
print("PASS: regularity, algebraic-dependence, positive-characteristic, and square-denominator controls")

# Binary-form scaling: use the actual Sylvester resultants and product discriminant.
T, k, l1, l0, q2, q1, q0 = S.symbols("T k l1 l0 q2 q1 q0")
linear = l1*T + l0
quadratic = q2*T*T + q1*T + q0
other_linear = q1*T + q0
assert S.cancel(S.resultant(k*linear, quadratic/k, T) - k*S.resultant(linear, quadratic, T)) == 0
assert S.cancel(S.resultant(k*linear, other_linear/k, T) - S.resultant(linear, other_linear, T)) == 0
assert S.factor(S.discriminant(linear*other_linear, T) - S.resultant(linear, other_linear, T)**2) == 0
print("PASS: unequal-degree scaling, equal-degree residual orbit, and fixed product discriminant")
print("PASS: independent affine-slice audit controls")
