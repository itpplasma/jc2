"""Construction (ii) run exactly on control c3 (nonmonomial-poleone-max s.5).
Oracle A: symbolic charts/series.  Oracle B: exact rational evaluation
(no series, no chart expansion) of the same claims."""
import sympy as sp
from fractions import Fraction as Fr
x, y, t, s, w = sp.symbols('x y t s w')
B = x**3*y**2; W = x**2*y
G = x*(1-B); H = W**3*(B-1)**2; S = sp.expand(G+H)
P = sp.expand(S**2-y); Q = sp.expand(S**3+S-sp.Rational(3,2)*x*y)
J = sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
print('deg S,P,Q,J:', sp.Poly(S,x,y).total_degree(), sp.Poly(P,x,y).total_degree(),
      sp.Poly(Q,x,y).total_degree(), sp.Poly(J,x,y).total_degree())
print('J(x,0)=', sp.factor(J.subs(y,0)), ' J(0,y)=', sp.factor(J.subs(x,0)))
# chart: m=2, x=Bb/t^2, y=t^3/Bb ; E: Bb=1+t s ; M: s=t w
Bb = sp.Symbol('Bb')
def chartE(f):  # Laurent in t at E, coefficients in s
    return sp.expand(f.subs({x: Bb/t**2, y: t**3/Bb}).subs(Bb, 1+t*s))
def val_t(expr, N=12):
    ser = sp.series(sp.together(expr), t, 0, N).removeO()
    ser = sp.expand(ser)
    for k in range(-12, N):
        c = sp.simplify(ser.coeff(t, k))
        if c != 0: return k, sp.factor(c)
    return None
for name, f in [('x',x),('y',y),('S',S),('P',P),('Q',Q),('J',J)]:
    print('v_E(%s), leading coeff:' % name, val_t(chartE(f), 14))
# residue of phi=Q^2/P^3 on E
pE = val_t(chartE(P))[1]; qE = val_t(chartE(Q))[1]
print('phi|E = q0^2/p0^3 =', sp.simplify(qE**2/pE**3))
# M chart restriction
def chartM(f):
    return sp.together(f.subs({x: Bb/t**2, y: t**3/Bb}).subs(Bb, 1+t*s).subs(s, t*w))
PM = sp.series(chartM(P), t, 0, 1).removeO(); QM = sp.series(chartM(Q), t, 0, 1).removeO()
print('(P,Q)|M =', sp.expand(PM), ',', sp.expand(QM))
# node curve N: v^2=u(u+1)^2 ; h o F divisible by y ; Gamma = {y=0}
u_, v_ = sp.symbols('u v'); h = v_**2-u_*(u_+1)**2
print('h(P|M,Q|M)=', sp.expand(h.subs({u_:PM, v_:QM})))
hF = sp.expand(h.subs({u_:P, v_:Q}))
qt, r = sp.div(sp.Poly(hF,x,y), sp.Poly(y,x,y))
print('y | h(P,Q):', r.is_zero, ' F|y=0 =', (P.subs(y,0), sp.expand(Q.subs(y,0))))
R = qt.as_expr()
print('cofactor R(x,0) =', sp.factor(R.subs(y,0)))
# ---- Oracle B: exact rationals, direct evaluation, no series ----
import random
random.seed(7)
Pf = sp.lambdify((x,y), P, 'sympy'); Qf = sp.lambdify((x,y), Q, 'sympy')
hf = sp.lambdify((x,y), hF, 'sympy'); Jf = sp.lambdify((x,y), J, 'sympy')
ok = all(hf(sp.Rational(random.randint(-50,50), random.randint(1,9)), 0) == 0 for _ in range(6))
ok &= all(Jf(sp.Rational(random.randint(-50,50), random.randint(1,9)), 0) == 1 for _ in range(6))
print('B: h(F(x0,0))=0 and J(x0,0)=1 at 6 random rationals:', ok)
for s0 in [sp.Rational(2,3), sp.Rational(-5,7), 3]:
    tt = sp.Rational(1, 10**6); Bv = 1+tt*s0
    X0, Y0 = Bv/tt**2, tt**3/Bv
    ph = Qf(X0,Y0)**2/Pf(X0,Y0)**3
    print('B: phi at t=1e-6, s=%s: %.9f' % (s0, float(ph)),
          ' t*y? v_E(y) check y/t^3=%.6f' % float(Y0/tt**3), ' x*t^2=%.6f' % float(X0*tt**2))
