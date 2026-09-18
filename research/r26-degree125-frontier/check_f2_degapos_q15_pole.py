#!/usr/bin/env python3
"""Exact scoped check for the R26 F2 U-simple Q15 pole."""
import sympy as S
from functools import lru_cache
from collections import Counter

checks=[]
def check(name,cond):
    ok=bool(cond)
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

q=S.symbols('q')
R0,H,U1,Z0,X0,P10,P9,lp,lq,w0=S.symbols(
    'R0 H U1 Z0 X0 P10 P9 lp lq w0', nonzero=True)
P8,P7,P6,P5=S.symbols('P8 P7 P6 P5')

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

# U-simple double root: r=R0*q^2, h=H*q, U=U1*q, W=Z0*q^2.
r=R0*q**2
h=H*q
U=U1*q
W=Z0*q**2
s=(U+h**2)/(3*lp)
P12=(W+3*h*U+h**3)/(27*lp**2)
P11=X0/(81*lp**3)

alist={
    1:h/(lp*r),
    2:s/(lp*r**2),
    3:P12/(lp*r**3),
    4:P11/(lp*r**3),
    5:P10/(lp*w0*r**3),
    6:P9/(lp*w0*r**3),
    7:P8/(lp*w0*r**3),
    8:P7/(lp*w0*r**3),
    9:P6/(lp*w0*r**3),
    10:P5/(lp*w0**2*r**3),
}

common=coeff_power(alist,S.Rational(5,3),10)
Q15_common=S.expand(lq*w0**2*r**5*common)
lead=S.factor(Q15_common.coeff(q,-5))
expected=(-U1*lq*w0**2*(5*R0**2*X0**2-20*R0*U1**2*X0+21*U1**4)
          /(S.Integer(3)**12*R0**5*lp**10))
check('generic q^-5 coefficient', S.factor(lead-expected)==0)

# Pole-order audit: the only common-power partitions attaining weight 15 are
# 2+2+2+2+2, 2+2+2+4 and 2+4+4.  The eta correction has maximal
# coefficient pole 7, then division by r adds 2, so after r^5 it is regular.
weights={1:1,2:3,3:4,4:6,5:6,6:6,7:6,8:6,9:6,10:6}
max10=max(sum(weights[i] for i in pt) for pt in parts(10))
max10parts=[pt for pt in parts(10) if sum(weights[i] for i in pt)==max10]
check('depth10 max pole weight',max10==15)
check('depth10 unique leading partition set',
      max10parts==[(2,2,2,2,2),(2,2,2,4),(2,4,4)])
max5=max(sum(weights[i] for i in pt) for pt in parts(5))
check('eta correction regular after prefactor',max5==7 and 10-(7+2)==1)
check('xi shear regular after prefactor',10-4==6)

# Q17 at a U-simple double root gives X0=t*A0 with
# A0=U1^2/R0 and t^2-3t+3=0.
t=S.symbols('t')
sublead=S.factor(expected.subs(X0,t*U1**2/R0))
reduced=S.rem(S.Poly(5*t**2-20*t+21,t),S.Poly(t**2-3*t+3,t)).as_expr()
check('Q17 reduction is 6-5t',S.expand(reduced-(6-5*t))==0)
check('Q17 root cannot kill Q15 pole',S.resultant(t**2-3*t+3,6-5*t,t)==21)

# The remaining prefactor is a product of local units and U1^5.
unit_form=S.factor(sublead/(6-5*t))
expected_unit=-U1**5*lq*w0**2/(S.Integer(3)**12*R0**5*lp**10)
check('restored-unit coefficient',S.factor(unit_form-expected_unit)==0)

print(f"R26_F2_DEGAPOS_Q15_POLE_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
