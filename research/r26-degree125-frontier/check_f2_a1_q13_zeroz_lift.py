#!/usr/bin/env python3
"""Exact scoped checks for R26 F2 a=1 Q13 zero-z lift."""
import sympy as S
from functools import lru_cache
from collections import Counter

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

q=S.symbols('q')
h,u,rh,z,K0,theta,P9,eta,xi=S.symbols('h u rh z K0 theta P9 eta xi')
r=q**2
R=r*rh
v=3*h*u-R
E=r*z
P11=(h*v-E)/81
P8,P7,P6,P5,P4,P3=S.symbols('P8 P7 P6 P5 P4 P3')
s=(h**2+r*u)/3
P12=(h**3+r*(v+3*h*u))/27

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
    return out

def Q13(P10):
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
        P3/r**3]
    b12=coeff_power(alist,S.Rational(5,3),12)
    b7=coeff_power(alist,S.Rational(4,3),7)
    return S.cancel(r**5*(b12-eta/(3*r)*b7+xi/r**2*alist[2]))

# Normalized local units: d=q, tau=w=lambda_P=lambda_Q=1.
# F10=243 P10+h z = q*K0.
Q0=Q13((-h*z+q*K0)/243)
lead4=S.factor(S.limit(q**4*Q0,q,0))
check('q^-4 square', lead4 == 5*h**2*K0**2/S.Integer(3)**14)

# After K0=0 write F10=q^2*theta, i.e. K10=q*theta.
Q1=Q13((-h*z+q**2*theta)/243)
check('q^-3 vanishes after lift', S.limit(q**3*Q1,q,0)==0)
lead2=S.factor(S.limit(q**2*Q1,q,0))
C=-h*rh+3*u**2+z
X=S.Integer(3)**7*P9
Y=X-3*h*theta+3*u*(C-u**2)
expected=5*(Y**2+C**3)/S.Integer(3)**16
check('q^-2 cusp', S.factor(lead2-expected)==0)

Xs=S.symbols('Xs')
check('cusp discriminant',
      S.factor(S.discriminant((Xs-3*h*theta+3*u*(C-u**2))**2+C**3,Xs)+4*C**3)==0)

Y0,C0,dC,dY=S.symbols('Y0 C0 dC dY')
check('singular cusp first differential',
      (2*Y0*dY+3*C0**2*dC).subs({Y0:0,C0:0})==0)

print(f"R26_F2_A1_Q13_ZEROZ_LIFT_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
