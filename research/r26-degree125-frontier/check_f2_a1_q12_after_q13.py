#!/usr/bin/env python3
"""Exact scoped checks for R26 F2 a=1 Q12 after the Q13 lift."""
import sympy as S
from functools import lru_cache
from collections import Counter

checks=[]
def check0(name, expr):
    ok=(S.factor(S.cancel(expr))==0)
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

q=S.symbols('q')
h,u,rh,z,theta,P9,P8,P7,P6,P5,P4,P3,P2,eta,xi=S.symbols(
    'h u rh z theta P9 P8 P7 P6 P5 P4 P3 P2 eta xi')
r=q**2
R=r*rh
v=3*h*u-R
E=r*z
P11=(h*v-E)/81
s=(h**2+r*u)/3
P12=(h**3+r*(v+3*h*u))/27
P10=(-h*z+q**2*theta)/243

@lru_cache(None)
def parts(n,m=1):
    if n==0:
        return ((),)
    return tuple((i,)+rest for i in range(m,n+1) for rest in parts(n-i,i))

def gbinom(p,k):
    out=S.Integer(1)
    for j in range(k):
        out*=p-j
    return out/S.factorial(k)

def coeff_power(alist,p,n):
    out=0
    for pt in parts(n):
        cnt=Counter(pt)
        k=len(pt)
        term=gbinom(p,k)*S.factorial(k)
        for i,m in cnt.items():
            term*=alist[i]**m/S.factorial(m)
        out+=term
    return S.expand(out)

alist=[None,
    h/r,
    s/r**2,
    P12/r**3,
    P11/r**3,
    P10/r**3,
    P9/r**3,
    P8/r**3,
    P7/r**3,
    P6/r**3,
    P5/r**3,
    P4/r**3,
    P3/r**3,
    P2/r**3]

Q13=S.cancel(r**5*(
    coeff_power(alist,S.Rational(5,3),12)
    -eta/(3*r)*coeff_power(alist,S.Rational(4,3),7)
    +xi/r**2*alist[2]))
Q12=S.cancel(r**5*(
    coeff_power(alist,S.Rational(5,3),13)
    -eta/(3*r)*coeff_power(alist,S.Rational(4,3),8)
    +xi/r**2*alist[3]))

def lcoeff(expr,k):
    return S.factor(S.expand(S.series(expr,q,0,1).removeO()).coeff(q,k))

C=-h*rh+3*u**2+z
Y=S.Integer(3)**7*P9-3*h*theta+3*u*(C-u**2)
F=S.expand(Y**2+C**3)
H12=S.expand(
    3*C**2*(2*rh*u+theta)
    +2*Y*(C*rh+3*rh*u**2+3*theta*u-S.Integer(3)**8*P8))

check0('Q13 cusp pole', lcoeff(Q13,-2)-5*F/S.Integer(3)**16)
check0('Q13 no odd pole', lcoeff(Q13,-1))
check0('Q12 inherited cusp pole', lcoeff(Q12,-4)+5*h*F/S.Integer(3)**17)
check0('Q12 no q^-3 algebraic pole', lcoeff(Q12,-3))
check0('Q12 residual normal form', lcoeff(Q12,-2)+5*H12/S.Integer(3)**17)
check0('Q12 no q^-1 algebraic pole', lcoeff(Q12,-1))
check0('nonsingular P8 pivot', S.diff(H12,P8)+2*S.Integer(3)**8*Y)

# Singular cusp: Q13 gives q^2|F automatically at C(0)=Y(0)=0.
# Q12 requires q^4 | hF+q^2 H12. Its first two coefficients force
# Y'(0)=0 and then C'(0)=0 when h(0) is a unit.
qq=S.symbols('qq')
h0,h1,c1,c2,y1,y2,D0,D1=S.symbols('h0 h1 c1 c2 y1 y2 D0 D1')
Cq=c1*qq+c2*qq**2
Yq=y1*qq+y2*qq**2
hq=h0+h1*qq
Hq=3*Cq**2*D0+2*Yq*D1
N=S.expand(hq*(Yq**2+Cq**3)+qq**2*Hq)
check0('singular first Hermite square', N.coeff(qq,2)-h0*y1**2)
check0('singular second Hermite cube', N.subs(y1,0).coeff(qq,3)-h0*c1**3)

# Contact zero-z compatibility control. Put h=q*H, u=R=z1=0,
# F10=q*K, P9=H*K/729 and P8=P7=0.
H,K=S.symbols('H K')
hC=q*H
P11C=S.Integer(0)
sC=hC**2/3
P12C=hC**3/27
P10C=q*K/243
P9C=H*K/729
zero=S.Integer(0)
alistC=[None,hC/r,sC/r**2,P12C/r**3,P11C/r**3,P10C/r**3,
        P9C/r**3,zero,zero,zero,zero,zero,zero,zero]
Q13C=S.cancel(r**5*(
    coeff_power(alistC,S.Rational(5,3),12)
    -eta/(3*r)*coeff_power(alistC,S.Rational(4,3),7)
    +xi/r**2*alistC[2]))
Q12C=S.cancel(r**5*(
    coeff_power(alistC,S.Rational(5,3),13)
    -eta/(3*r)*coeff_power(alistC,S.Rational(4,3),8)
    +xi/r**2*alistC[3]))
for k in range(-6,0):
    check0(f'contact control Q13 q^{k}', lcoeff(Q13C,k))
    check0(f'contact control Q12 q^{k}', lcoeff(Q12C,k))

# Literal polynomial common-power control in the F2 degree pair.
x,y=S.symbols('x y')
w=x*y**5
rp=(w-1)**2*(w-2)**2
Hpoly=x*rp+x*y/3
Ppoly=Hpoly**3
Qpoly=Hpoly**5
J=S.factor(S.diff(Ppoly,x)*S.diff(Qpoly,y)-S.diff(Ppoly,y)*S.diff(Qpoly,x))
check0('common-power H degree 25', S.Poly(S.expand(Hpoly),x,y).total_degree()-25)
check0('common-power P degree 75', S.Poly(S.expand(Ppoly),x,y).total_degree()-75)
check0('common-power Q degree 125', S.Poly(S.expand(Qpoly),x,y).total_degree()-125)
check0('common-power Jacobian zero', J)

print(f"R26_F2_A1_Q12_AFTER_Q13_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
