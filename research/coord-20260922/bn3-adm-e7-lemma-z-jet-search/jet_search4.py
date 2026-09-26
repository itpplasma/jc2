import sympy as sp
x, y, z, s, L, mu, t = sp.symbols('x y z s L mu t')

def chart(f):
    return sp.expand(f.subs({x: L*z**-2, y: L*z**-3}).subs(L, 1+z**7*s))

def vM_sub(f, s0v):
    g = sp.expand(chart(f).subs(s, s0v+z*mu))
    num, den = sp.fraction(sp.together(g))
    onum = min(m[0] for m in sp.Poly(sp.expand(num), z, mu).monoms())
    oden = min(m[0] for m in sp.Poly(sp.expand(den), z, mu).monoms())
    return onum-oden

h = x*(y**2-x**3)**2
g1 = y**2 - x**3   # v_E=1, weighted degree 6, first valid box layer
c0v = sp.Rational(-4); s0v = sp.Rational(1, 2)
U = 1 + c0v*h + t*g1
D = lambda f: sp.expand(2*x*sp.diff(f,x)+3*y*sp.diff(f,y))
P_ = x*U**2; Q_ = y*U**3
J_ = sp.expand(sp.diff(P_,x)*sp.diff(Q_,y) - sp.diff(P_,y)*sp.diff(Q_,x))
UpDU = sp.expand(U + D(U))

# order-in-z of U at p=(z=0,s0=1/2), as a function of t, to find special t
# that raises v_M(U) beyond 1 (try to help S3) -- still must fail by the proof.
Uz = sp.series(chart(U).subs(s, s0v + z*mu), z, 0, 3).removeO()
Uz = sp.expand(Uz)
coeff_z1 = Uz.coeff(z, 1)
print('U near p, z^1 coefficient (function of mu,t):', sp.expand(coeff_z1))
tstar = sp.solve(sp.Eq(coeff_z1.coeff(mu,1), 0), t)
print('t killing the leading z-order term (mu-coefficient) ->', tstar)

for tv in [sp.Rational(0), sp.Rational(1,7), sp.Rational(-3,2)] + (tstar if tstar else []):
    vU = vM_sub(U.subs(t, tv), s0v)
    vUpDU = vM_sub(UpDU.subs(t, tv), s0v)
    vJ_r1 = vM_sub(J_.subs(t, tv), s0v)
    vJ_r2 = 4*vU + vUpDU
    print('t=%s : v_M(U)=%s v_M(U+DU)=%s route1(J)=%s route2=%s' %
          (tv, vU, vUpDU, vJ_r1, vJ_r2))
