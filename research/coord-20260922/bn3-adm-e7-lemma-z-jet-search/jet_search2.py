import sympy as sp
x, y, z, s, L, mu, t = sp.symbols('x y z s L mu t')

def vA(f):
    P = sp.Poly(sp.expand(f), x, y)
    byd = {}
    for (i, j), co in P.terms():
        byd.setdefault(2*i+3*j, 0); byd[2*i+3*j] += co*L**(i+j)
    best=None
    for d, fd in byd.items():
        g = sp.Poly(sp.expand(fd.subs(L, L+1)), L)
        r = min(m[0] for m in g.monoms())
        val = -d+7*r
        best = val if best is None else min(best, val)
    return best

def chart(f):
    return sp.expand(f.subs({x: L*z**-2, y: L*z**-3}).subs(L, 1+z**7*s))

def vM_sub(f, s0):
    g = sp.expand(chart(f).subs(s, s0+z*mu))
    num, den = sp.fraction(sp.together(g))
    onum = min(m[0] for m in sp.Poly(sp.expand(num), z, mu).monoms())
    oden = min(m[0] for m in sp.Poly(sp.expand(den), z, mu).monoms())
    return onum-oden

h = x*(y**2-x**3)**2
g16 = x**2*(y**2-x**3)**2   # a=2,b=2, weighted degree 16
print('v_E(h)=', vA(h), ' v_E(g16)=', vA(g16))

U = 1 - 4*h + t*g16
D = lambda f: sp.expand(2*x*sp.diff(f,x)+3*y*sp.diff(f,y))
Uc = sp.expand(chart(U).subs(z,0))   # U|E as poly in s
print('U|E (layer-1 box, symbolic t) =', sp.expand(Uc))

# equations: S2 requires U|E(s0)=0 for some s0; solve jointly for (t,s0) with a
# convenient normalization s0=1/2 (perturb around the c7 zero) -- unknowns: t;
# equation: Uc(s=1/2)=0
eq_S2_at_half = sp.Eq(Uc.subs(s, sp.Rational(1,2)), 0)
print('S2 equation fixing s0=1/2:', eq_S2_at_half, ' -> t =', sp.solve(eq_S2_at_half, t))

# generic case: for GENERIC t (S2 holding at whatever its own zero s0(t) is),
# verify v_M(J)=4 always, by scanning several rational t and the induced s0.
import random
random.seed(1)
P_ = x*U**2; Q_ = y*U**3
J_ = sp.expand(sp.diff(P_,x)*sp.diff(Q_,y) - sp.diff(P_,y)*sp.diff(Q_,x))
UpDU = sp.expand(U + D(U))
for tv in [sp.Rational(0), sp.Rational(1,3), sp.Rational(-2,5), sp.Rational(7,11)]:
    Ucv = sp.expand(Uc.subs(t, tv))
    roots = sp.solve(sp.Eq(Ucv, 0), s)
    roots = [r for r in roots if r.is_real or r.is_number]
    if not roots:
        continue
    s0 = roots[0]
    vU = vM_sub(U.subs(t, tv), s0)
    vUpDU = vM_sub(UpDU.subs(t, tv), s0)
    vJ_route2 = 4*vU + vUpDU
    vJ_route1 = vM_sub(J_.subs(t, tv), s0)
    print('t=%s s0=%s: v_M(U)=%s v_M(U+DU)=%s route2=%s route1=%s' %
          (tv, s0, vU, vUpDU, vJ_route2, vJ_route1))
