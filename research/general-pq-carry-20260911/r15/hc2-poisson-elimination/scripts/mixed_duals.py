#!/usr/bin/env python3
"""Unbounded dual producer for a*r^m+q^k and its polynomial Poisson shears."""
from pathlib import Path
import json
from poisson import *
ROOT=Path(__file__).resolve().parents[1]
def mixed_dual(i,j,e,n,m,k,a=1):
    degree=k+n*m;weight=i-n*j
    if weight%degree:return s.S.Zero
    rho=s.Rational(a)*m*n*(-s.Rational(1,4))**m/k
    return (-s.Rational(1,4))**j*s.Rational(1,2)**e*rho**(weight//degree)
def shear(P,n,h,sign=1):
    h=sign*h
    return parse(expr(P).subs({w:w+q**n*h,r:r+(2*w-1)*h+q**n*h*h},simultaneous=True),n)
def value(P,function):return sum(c*function(*v) for v,c in P.items())
if __name__=='__main__':
    records=[];checks=0
    for n in (2,4,6,8):
        for m in (1,2,3):
            for k in (1,2,3,4):
                for a in (1,-1,2):
                    F=parse(a*r**m+q**k,n);D=k+n*m;rho=s.Rational(a)*m*n*(-s.Rational(1,4))**m/k
                    dual=lambda i,j,e:mixed_dual(i,j,e,n,m,k,a)
                    for v in support_triangle(6):
                        assert value(bracket(F,mono(*v),n),dual)==0;checks+=1
                    assert dual(0,0,0)==1
                    records.append({'n':n,'m':m,'k':k,'a':a,'quotient_degree':D,'rho':str(rho),
                                    'dual':'[D divides i-n*j] * (-1/4)^j * 2^(-e) * rho^((i-n*j)/D)'})
    shear_checks=0
    for n in (2,4,6,8):
        for h in (s.S.One,q,1+q*q):
            base=parse(r*r+q,n);F=shear(base,n,h)
            assert shear(F,n,h,-1)==base
            dual=lambda i,j,e:mixed_dual(i,j,e,n,2,1)
            for v in support_triangle(2):
                B=bracket(F,mono(*v),n)
                assert value(shear(B,n,h,-1),dual)==0;shear_checks+=1
    out={'status':'PASS','mixed_binomial_families':len(records),'exact_column_checks':checks,
         'sheared_mixed_column_checks':shear_checks,'families':records}
    (ROOT/'results/mixed-duals.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='families'},indent=2))
