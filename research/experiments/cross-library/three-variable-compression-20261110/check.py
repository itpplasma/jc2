"""Exact checks for the three-variable compression packet (sympy, rational arithmetic)."""
import sympy as sp

x, y, z, t, s, a, b, c, P, Q, T = sp.symbols('x y z t s a b c P Q T')
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name)

# --- 1. the three-variable map (docs/control-normalization.md, Theorem C)
h = 1 + x*y
A = h**3*z + y**2*h*(4 + 3*x*y)
B = y + 3*x*h**2*z + 3*x*y**2*(4 + 3*x*y)
C = 2*x - 3*x**2*y - x**3*z
J = sp.Matrix([A, B, C]).jacobian([x, y, z]).det()
check('Jacobian of (a,b,c) is -2', sp.expand(J) == -2)

tt = y + 1/x
g = lambda u: C*u**3 - 2*u**2 + B*u - 2*A
dg = lambda u: 3*C*u**2 - 4*u + B
check('g(t)=0 for t=y+1/x', sp.simplify(g(tt)) == 0)
check("g'(t)=2/x", sp.simplify(dg(tt) - 2/x) == 0)

# --- 2. z-linearity and the direction vector
A0, B0, C0 = [e.subs(z, 0) for e in (A, B, C)]
dA, dB, dC = [sp.expand(sp.diff(e, z)) for e in (A, B, C)]
check('map is affine-linear in z', all(sp.expand(sp.diff(e, z, 2)) == 0 for e in (A, B, C)))
check('direction vector is (h^3, 3x h^2, -x^3)',
      sp.expand(dA - h**3) == 0 and sp.expand(dB - 3*x*h**2) == 0 and sp.expand(dC + x**3) == 0)
# direction lies in the plane c*t^3 + b*t - 2a = 0 for t = h/x, so each surface t=const maps into a plane
check('direction is parallel to the plane of cubics vanishing at t',
      sp.simplify(dC*tt**3 + dB*tt - 2*dA) == 0)

# --- 3. the hyperplane x=0 is mapped isomorphically onto the plane c=0
check('on x=0: (a,b,c)=(z+4y^2, y, 0)',
      (sp.expand(A.subs(x, 0) - (z + 4*y**2)) == 0 and B.subs(x, 0) == y and C.subs(x, 0) == 0))
# the other component of the preimage of c=0
check('c = x*(2-3xy-x^2 z)', sp.expand(C - x*(2 - 3*x*y - x**2*z)) == 0)

# --- 4. discriminant of the cubic equals the trace discriminant (C2) up to a constant
gT = c*T**3 - 2*T**2 + b*T - 2*a
disc = sp.discriminant(gT, T)
Delta = 4*b**2 - 4*c*b**3 - 64*a + 72*a*b*c - 108*a**2*c**2
check('disc_t(c t^3-2t^2+bt-2a) = Delta of (C2)', sp.expand(disc - Delta) == 0)

# --- 5. the plane at infinity {t^2 s-coefficient = 0} meets the discriminant in a line and a cuspidal cubic
e = sp.symbols('e')
ghom = c*T**3 + e*T**2 + b*T - 2*a          # e is the coefficient fixed to -2 in the affine chart
dh = sp.discriminant(ghom, T)
check('discriminant restricted to e=0 is -4c(b^3+27 a^2 c)',
      sp.expand(dh.subs(e, 0) + 4*c*(b**3 + 27*a**2*c)) == 0)

# --- 6. plane case: Jacobian of the tangent-line correspondence in the chart (tau, Q)
d = 3
co = sp.symbols('u0:12')
g0 = sum(co[i]*T**i for i in range(4))
g1 = sum(co[4+i]*T**i for i in range(4))
g2 = sum(co[8+i]*T**i for i in range(4))
Pexpr = -(g0 + g2*Q)/g1
W = lambda f1, f2: sp.expand(f1*sp.diff(f2, T) - sp.diff(f1, T)*f2)
check('dP/dtau * g1^2 = -(W(g1,g0) + Q*W(g1,g2)) for cubic g0,g1,g2',
      sp.cancel(sp.diff(Pexpr, T)*g1**2 + (W(g1, g0) + Q*W(g1, g2))) == 0)

# --- 7. homogeneous Wronskian of two binary forms of degree d has degree 2d-2
G1 = sum(co[4+i]*T**i*s**(3-i) for i in range(4))
G2 = sum(co[8+i]*T**i*s**(3-i) for i in range(4))
Wh = sp.expand((sp.diff(G1, s)*sp.diff(G2, T) - sp.diff(G1, T)*sp.diff(G2, s))/d)
check('homogeneous Wronskian of cubics is a quartic form',
      sp.Poly(Wh, T, s).is_homogeneous and sp.Poly(Wh, T, s).total_degree() == 4)
check('it restricts to the affine Wronskian at s=1', sp.expand(Wh.subs(s, 1) - W(g1, g2)) == 0)

# --- 8. coordinate-plane sections of the three-variable family: zeros of the direction Wronskian
for name, f1, f2 in [('b=const (free a,c)', sp.Integer(-2), T**3),
                     ('c=const (free a,b)', sp.Integer(-2), T),
                     ('a=const (free b,c)', T, T**3)]:
    H1 = sp.expand(sp.Poly(f1, T).as_expr().subs(T, T/s)*s**3)
    H2 = sp.expand(sp.Poly(f2, T).as_expr().subs(T, T/s)*s**3)
    Wq = sp.factor(sp.expand((sp.diff(H1, s)*sp.diff(H2, T) - sp.diff(H1, T)*sp.diff(H2, s))/3))
    common = sp.gcd(H1, H2)
    print(f'INFO section {name}: forms ({H1}, {H2}), gcd {common}, direction Wronskian {Wq}')

print('ALL PASS' if all(ok) else 'SOME FAIL', f'({sum(ok)}/{len(ok)})')
