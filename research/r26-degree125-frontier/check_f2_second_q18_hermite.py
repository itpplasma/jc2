#!/usr/bin/env python3
"""Exact scoped checks for the R26 second-Q18 Hermite divisor."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols('T')
a=S.symbols('a1:8')
Ahat=1+sum(a[i-1]*T**i for i in range(1,8))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

b7=S.expand(cp(S.Rational(5,3),7))
r,w,h,s,P12,P11,P10,P9,P8,eta=S.symbols('r w h s P12 P11 P10 P9 P8 eta')
lamP,lamQ=S.symbols('lamP lamQ', nonzero=True)
sub={
    a[0]:r**2*h/(lamP*r**3),
    a[1]:r*s/(lamP*r**3),
    a[2]:P12/(lamP*r**3),
    a[3]:P11/(lamP*r**3),
    a[4]:P10/(lamP*w*r**3),
    a[5]:P9/(lamP*w*r**3),
    a[6]:P8/(lamP*w*r**3),
}
corr7=-eta/(3*w*r)*(S.Rational(4,3)*a[1]+S.Rational(2,9)*a[0]**2)
Q18=S.factor(lamQ*w*r**5*(b7+corr7).subs(sub))
n18,d18=S.fraction(S.together(Q18))
check('Q18 denominator is scalar*r^2', S.factor(d18/(19683*lamP**7*r**2))==1)

F6=(729*lamP**4*P12**2
    -486*lamP**3*P12*s*h
    +108*lamP**2*P12*h**3
    -81*lamP**3*s**3
    +162*lamP**2*s**2*h**2
    -63*lamP*s*h**4+7*h**6)
F7=(729*lamP**4*P12**2*h
    +729*lamP**4*P12*s**2
    -972*lamP**3*P12*s*h**2
    +189*lamP**2*P12*h**4
    -324*lamP**3*s**3*h
    +378*lamP**2*s**2*h**3
    -126*lamP*s*h**5+13*h**7)
U=3*lamP*s-h**2
V=27*lamP**2*P12-h**3
W=V-3*h*U
check('F6 cusp identity', S.expand(F6-(W**2-3*U**3))==0)
check('F7 companion identity', S.expand(F7-(h*F6+3*U**2*W))==0)

# n18=-lamQ*I7.  Extract I7=5*w*F7+r*G7.
I7=S.factor(-n18/lamQ)
G7=S.factor((I7-5*w*F7)/r)
check('second-layer decomposition exact', S.expand(I7-(5*w*F7+r*G7))==0)
check('G7 mod r coefficient',
      S.factor(G7.subs(r,0)+810*lamP**3*w*P11*W)==0)

# The second layer after r|F7 is r | F7/r -162*lamP^3*P11*W.
H=S.symbols('H')
formal=S.expand(5*w*H + G7.subs(r,0))
check('coefficient 162 after cancelling 5w',
      S.factor(formal/(5*w) - (H-162*lamP**3*P11*W))==0)

# Canonical multiplicity split r=d^2*tau, sigma=d*tau.
d,tau,u,v=S.symbols('d tau u v')
sigma=d*tau
B=h*(v**2-3*sigma*u**3)+3*sigma*u**2*v
# Under U=sigma*u, W=sigma*v, F7=sigma^2*B.
check('F7 multiplicity split',
      S.expand((h*((sigma*v)**2-3*(sigma*u)**3)
                +3*(sigma*u)**2*(sigma*v))-sigma**2*B)==0)
# H7=tau*B, W=sigma*v, so the second layer is tau*(B-162 L^3 d P11 v).
E=S.expand(tau*B-162*lamP**3*P11*sigma*v)
X=S.expand(B-162*lamP**3*d*P11*v)
check('second layer factors through tau', S.expand(E-tau*X)==0)
check('r factor quotient is d^2', S.factor((d**2*tau)/tau-d**2)==0)
check('zeroth Hermite residue', S.factor(X.subs(d,0)-h*v**2)==0)

# Local first derivative: model d=z, tau=t0+t1*z, and expand to first order.
z=S.symbols('z')
h0,h1,u0,u1,v0,v1,p0,p1,t0,t1=S.symbols(
    'h0 h1 u0 u1 v0 v1 p0 p1 t0 t1')
loc={
    d:z,
    tau:t0+t1*z,
    h:h0+h1*z,
    u:u0+u1*z,
    v:v0+v1*z,
    P11:p0+p1*z,
}
Xloc=S.expand(X.subs(loc))
X0=S.expand(Xloc.subs(z,0))
X1=S.expand(S.diff(Xloc,z).subs(z,0))
check('local value hv^2', S.expand(X0-h0*v0**2)==0)
check('noncontact derivative when v0=0',
      S.expand(X1.subs(v0,0)+3*h0*t0*u0**3)==0)
contact_expected=v0*(h1*v0+3*t0*u0**2-162*lamP**3*p0)
check('h-contact derivative formula',
      S.expand(X1.subs(h0,0)-contact_expected)==0)

print(f'R26_F2_SECOND_Q18_PASS {sum(ok for _,ok in checks)}/{len(checks)}')
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
