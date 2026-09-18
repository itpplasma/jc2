#!/usr/bin/env python3
"""Native CRT towers, rational Hamiltonian times and critical-value oracles."""
import json
from math import comb, factorial
import sympy as s
x,y,h,z,w=s.symbols('x y h z w')
checks=0

def zero(expr):
    global checks
    assert s.cancel(expr)==0, s.factor(expr)
    checks+=1

def jac(P,Q):
    return s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)

# A fixed nonsingular P with two components at P=0. Not a sequence of new P's.
P=x+x**2*y
old=s.Integer(0)
towers=[]
for m in range(1,9):
    b=(1-z)**m*sum(s.Integer(comb(m+j-1,j))*z**j for j in range(m))
    b=s.expand(b)
    zero(s.rem(b-1,z**m,z))
    zero(s.rem(b,(1-z)**m,z))
    bnative=s.expand(b.subs(z,1+x*y))
    zero(s.rem(bnative,x**m,x))
    fm=s.cancel(jac(P,bnative)/P**m)
    assert fm.is_polynomial(x,y)
    checks+=1
    zero(jac(P,bnative)-P**m*fm)
    expected=(-1)**m*s.Integer(factorial(2*m-1)//(factorial(m-1)**2))*y**(m-1)
    zero(fm-expected)
    # Exact polynomial transition P*R_m-R_(m-1), with R_0=0.
    transition=s.cancel(bnative/P**(m-1)-old)
    assert transition.is_polynomial(x,y)
    checks+=1
    old=bnative/P**m
    towers.append({'pole_depth':m,'native_rhs':str(fm)})

# Direct original-plane differentiation, separate from the p,h derivation.
cases=[]
for d in range(1,6):
    for k in range(1,5):
        hn=x**k*y
        pn=x+x**(k*d+1)*y**d
        I=sum(s.binomial(k-1,j)*h**(d*j+1)/s.Integer(d*j+1) for j in range(k))
        q0=I.subs(h,hn)/pn**k
        zero(jac(pn,q0)-1)
        zero(jac(pn,hn)-x**k*(1+hn**d))
        zero(s.diff(I,h)-(1+h**d)**(k-1))
        C=sum((-1)**j*s.binomial(k-1,j)/s.Integer(d*j+1) for j in range(k))
        zero(s.rem(I-C*h,1+h**d,h))
        zero(C-s.Rational(factorial(k-1)*d**(k-1),s.prod(d*j+1 for j in range(1,k))))
        assert C!=0; checks+=1
        cases.append({'d':d,'k':k,'polar_coefficient':str(C),'time_degree':d*(k-1)+1})

# A second exact oracle: resultant of the k=2 time polynomial.
branch=[]
for d in range(1,10):
    I=h+h**(d+1)/s.Integer(d+1)
    C=s.Rational(d,d+1)
    R=s.resultant(I-w,1+h**d,h)
    zero(R-(-1)**d*(w**d+C**d))
    zero(s.gcd(w**d+C**d,s.diff(w**d+C**d,w))-1)
    branch.append({'degree':d+1,'critical_value_polynomial':str(w**d+C**d)})

# Same P, arbitrary prescribed pole vectors: a rational primitive need not descend.
q0=y/(1+x*y)
zero(jac(P,q0)-1)
zero(s.cancel(q0-(1/x-1/P)))
# At x=0 it is regular; at 1+xy=0 its sole coefficient is -1/P.
print(json.dumps({'status':'PASS','assertions':checks,'fixed_source_towers':towers,
                  'rational_time_controls':cases,'branch_resultants':branch,
                  'scope':'finite exact corroboration; module isomorphism proved in packet'},indent=2))
