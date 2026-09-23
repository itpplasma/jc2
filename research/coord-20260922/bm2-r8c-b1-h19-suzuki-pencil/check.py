# sympy oracle for bm2-r8c-b1-h19-suzuki-pencil (exact, symbolic eta,lam)
from sympy import symbols, expand, factor, discriminant, diff, simplify, Poly, factor_list, Rational, solve, resultant, sqrt, QQ
f,u,x,y,t,eta,lam,s = symbols('f u x y t eta lam s')
ok = lambda name,c: print(('PASS ' if c else 'FAIL ')+name)
g = y**2 - x*(x+eta)**2
gam = (u**2, u**3+eta*u)
# E1: g o gamma = 0
ok('E1 g(gamma)=0', expand(g.subs({x:gam[0],y:gam[1]},simultaneous=True))==0)
# E2: singular fibres of g: disc_x of x(x+eta)^2+t  ~ t*(27t-4eta^3)
D = factor(discriminant(x*(x+eta)**2 + t, x))
ok('E2 disc = -t(27t+... ) roots t=0, 4eta^3/27', set(solve(D,t))=={0, 4*eta**3/27})
t1 = 4*eta**3/27
# E3: fibre g=t1 is the nodal cubic y^2=(x+eta/3)^2 (x+4eta/3)
ok('E3 g-t1 factor', expand(x*(x+eta)**2 + t1 - (x+eta/3)**2*(x+4*eta/3))==0)
# E3b: g-t, t in {0,t1}, irreducible over Q(eta) (as polys in x,y)
for tv in (0,t1):
    fl = factor_list(expand(g - tv), x, y)
    ok('E3b g-%s irreducible'%tv, len(fl[1])==1 and fl[1][0][1]==1)
# E4: model (a') on C x C*: P=u^2, Q=u^3+eta u+lam f/u, J=-2lam, g o F = f*H, H Laurent
P = u**2; Q = u**3+eta*u+lam*f/u
J = simplify(diff(P,f)*diff(Q,u)-diff(P,u)*diff(Q,f))
ok('E4a J=-2lam', simplify(J+2*lam)==0)
G = expand(g.subs({x:P,y:Q},simultaneous=True))
H = simplify(G/f)
ok('E4b H = 2lam(u^2+eta)+lam^2 f/u^2', simplify(H-(2*lam*(u**2+eta)+lam**2*f/u**2))==0)
# E5: fold control F_S=(u^2+f, u^3+(eta+3f/2)u): J=eta+3f/2, g o F_S = f*H_S polynomial, H_S(0,u)=-eta(u^2+eta)
PS = u**2+f; QS = u**3+(eta+Rational(3,2)*f)*u
JS = expand(diff(PS,f)*diff(QS,u)-diff(PS,u)*diff(QS,f))
ok('E5a J_S=eta+3f/2', expand(JS-(eta+Rational(3,2)*f))==0)
GS = expand(g.subs({x:PS,y:QS},simultaneous=True))
qS, rS = Poly(GS, f).div(Poly(f, f))
ok('E5b f | g o F_S', rS.is_zero)
HS = qS.as_expr()
ok('E5c H_S(0,u)=-eta(u^2+eta)', expand(HS.subs(f,0)+eta*(u**2+eta))==0)
# E5d: F_S = (X, -X'^3/2+(eta+3X/2)X') after automorphism (P,u): finite of degree 3 in u
QS2 = expand(QS.subs(f, x-u**2))
ok('E5d Q_S(f=P-u^2) = -u^3/2+(eta+3P/2)u', expand(QS2-(-u**3/2+(eta+Rational(3,2)*x)*u))==0)
# E6: generic-point preimage count of model (a'): u^2=x has 2 roots, f solved linearly -> d=2
ok('E6 (a\') f = u(y-u^3-eta u)/lam', simplify(Q.subs(f, u*(y-u**3-eta*u)/lam) - y)==0)
