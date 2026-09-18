#!/usr/bin/env python3
"""Exact scoped checks for R26 F2 a=1 Q13 contact-nonzero elimination."""
import math
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols("T")
a=S.symbols("a1:13")
eta,xi,c=S.symbols("eta xi c", nonzero=True)
A=1+sum(a[i-1]*T**i for i in range(1,13))
B=(A**S.Rational(5,3)
   -eta/(3*c)*T**5*A**S.Rational(4,3)
   +xi/c**2*T**10*A)
def coeff(expr,n):
    return S.expand(S.series(expr,T,0,n+1).removeO()).coeff(T,n)

b12=S.expand(coeff(B,12))
poly=S.Poly(b12,*a)
check("a4^3 coefficient", poly.coeff_monomial(a[3]**3)==S.Rational(-5,81))

pole={1:1,2:2,3:3,4:5,5:6,6:6,7:6,8:6,9:6,10:6,11:6,12:6}
def parts(n,m=1):
    if n==0:
        yield ()
        return
    for j in range(m,n+1):
        for rest in parts(n-j,j):
            yield (j,)+rest

weights=[(sum(pole[j] for j in p),p) for p in parts(12)]
mx=max(v for v,_ in weights)
maxparts=[p for v,p in weights if v==mx]
check("unique common-power maximal pole", mx==15 and maxparts==[(4,4,4)])

eta_weights=[sum(pole[j] for j in p) for p in parts(7)]
check("eta transport below leading pole", max(eta_weights)+2 <= 10)
check("xi transport below leading pole", pole[2]+4 <= 6)

# Literal source-band minima from 5 i-j = 15-d and 25-d.
for depth in (11,12):
    pmin=math.ceil((15-depth)/5)
    qmin=math.ceil((25-depth)/5)
    check(f"depth {depth} P minimum w power", pmin==1)
    check(f"depth {depth} Q minimum w power", qmin==3)

alpha,d1,t0,z0,lp,lq=S.symbols(
    "alpha d1 t0 z0 lambda_P lambda_Q", nonzero=True)
a4lead=-z0/(81*lp**4*d1**5*t0**2)
lead=S.factor(lq*alpha**2*(d1**2*t0)**5*S.Rational(-5,81)*a4lead**3)
expected=5*lq*alpha**2*z0**3/(81**4*lp**12*d1**5*t0)
check("Q13 q^-5 coefficient", S.factor(lead-expected)==0)

print(f"R26_F2_A1_Q13_CONTACT_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
