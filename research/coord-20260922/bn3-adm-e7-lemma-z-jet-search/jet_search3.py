import sympy as sp
x, y, z, s, L, mu, c, t, s0 = sp.symbols('x y z s L mu c t s0')

def chart(f):
    return sp.expand(f.subs({x: L*z**-2, y: L*z**-3}).subs(L, 1+z**7*s))

def vM_sub(f, s0v):
    g = sp.expand(chart(f).subs(s, s0v+z*mu))
    num, den = sp.fraction(sp.together(g))
    onum = min(m[0] for m in sp.Poly(sp.expand(num), z, mu).monoms())
    oden = min(m[0] for m in sp.Poly(sp.expand(den), z, mu).monoms())
    return onum-oden

h = x*(y**2-x**3)**2
g1 = y**2 - x**3            # weighted degree 6, v_E(g1)=1: the first valid
                             # "E-value>=1" correction term (found by scanning
                             # all x^b(y^2-x^3)^a, a<=5,b<=9: g1 is the unique
                             # minimal-weighted-degree hit at d=6; next are
                             # d=12,14,18,20,24,...).
U = 1 + c*h + t*g1
D = lambda f: sp.expand(2*x*sp.diff(f,x)+3*y*sp.diff(f,y))
Uc = sp.expand(chart(U).subs(z,0))   # U|E, a polynomial in s (2 unknowns c,t)
print('unknowns: c, t (2).  U|E(s) =', Uc)
print('equation count: S2 is 1 equation U|E(s0)=0 in 3 unknowns (c,t,s0);')
print('S1, S3 are then checked (not additional free unknowns -- they are')
print('the pass/fail tests on the resulting 1-parameter family of solutions).')

# Solve S2: U|E(s0)=0 for t, in terms of c, s0 (1 eq, keeps 2-dim family (c,s0))
sol = sp.solve(sp.Eq(Uc.subs(s, s0), 0), t)
print('S2 solved for t(c,s0):', sol)
tval = sol[0]

Usub = U.subs(t, tval)
UpDU = sp.expand(Usub + D(Usub))
P_ = x*Usub**2; Q_ = y*Usub**3
J_ = sp.expand(sp.diff(P_,x)*sp.diff(Q_,y) - sp.diff(P_,y)*sp.diff(Q_,x))

for (cv, s0v) in [(sp.Rational(-4), sp.Rational(1,2)),   # recover c7 (t->0)
                  (sp.Rational(1), sp.Rational(1,3)),
                  (sp.Rational(-2,3), sp.Rational(2)),
                  (sp.Rational(5), sp.Rational(-1,4))]:
    Uv = Usub.subs({c: cv, s0: s0v})
    UpDUv = UpDU.subs({c: cv, s0: s0v})
    Jv = J_.subs({c: cv, s0: s0v})
    vU = vM_sub(Uv, s0v)
    vUpDU = vM_sub(UpDUv, s0v)
    vJ_r1 = vM_sub(Jv, s0v)
    vJ_r2 = 4*vU + vUpDU
    print('c=%s s0=%s t=%s : v_M(U)=%s v_M(U+DU)=%s route1(J)=%s route2(4vU+v(U+DU))=%s'
          % (cv, s0v, sp.nsimplify(tval.subs({c:cv, s0:s0v})), vU, vUpDU, vJ_r1, vJ_r2))
