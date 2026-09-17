#!/usr/bin/env python3
"""Exact regression checks for R16-G1. Written all-index proofs are separate.

Run: python scripts/check_finite_end.py > results.json
No network, no numerical root finding, no universal claim from finite ranges.
"""
from __future__ import annotations
import hashlib
import json
import math
import platform
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sympy as s

x,y,z,p,u,v,U,V=s.symbols('x y z p u v U V')
counts: Counter[str] = Counter()

def check(name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(name)
    counts[name.split(':')[0]] += 1

def zero(name: str, expr: s.Expr) -> None:
    check(name, s.cancel(expr) == 0)

def jac(a: s.Expr,b: s.Expr) -> s.Expr:
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)

def hermite(e: int,n: int) -> tuple[s.Expr,s.Expr]:
    E=(1-u)**n*sum(s.binomial(n+j-1,j)*u**j for j in range(n))
    f0=-sum(u**j for j in range(n))/s.Integer(e)
    f1=sum((-1)**j*s.binomial(e+j,j+1)*(u-1)**j for j in range(n))/s.Integer(e)
    return s.expand(E*f0+(1-E)*f1),s.expand(E)

def op(e: int,f: s.Expr) -> s.Expr:
    return s.expand(((e+1)*u-e)*f+u*(u-1)*s.diff(f,u))

def poly_rem(a: s.Expr,b: s.Expr,variable: s.Symbol=u) -> s.Expr:
    return s.rem(a,b,variable)

for e in range(1,9):
    W=1+x**e*y; P=x*W; H=W**e/s.Integer(e); q=x**(-e)/s.Integer(e)
    zero('native:constant rational Jacobian',jac(P,q)-1)
    zero('native:polynomial Jacobian',jac(P,H)-P**e)
    zero('native:D W',jac(P,W)-x**e*W)
    zero('native:submersion chart',s.diff(P,x).subs(x,0)-1)
    zero('native:transverse frame pole',-s.diff(q,x)-x**(-e-1))
    qlocal=y*sum(W**(j-e) for j in range(e))/e
    zero('native:second local primitive',jac(P,qlocal)-1)
    zero('native:gluing cocycle',q-qlocal-1/(e*P**e))
    sub={x:1/z,y:p*z**(e+1)-z**e}
    zero('fibre:P',P.subs(sub,simultaneous=True)-p)
    zero('fibre:W',W.subs(sub,simultaneous=True)-p*z)
    zero('fibre:q',q.subs(sub,simultaneous=True)-z**e/e)
    zero('fibre:differential',-s.diff(1/z,z)/(1/z)**(e+1)-s.diff(z**e/e,z))
    xx=1/z; yy=p*z**(e+1)-z**e
    zero('fibre:wedge',s.diff(xx,p)*s.diff(yy,z)-s.diff(xx,z)*s.diff(yy,p)-z**(e-1))
    # The special-fibre leading coefficient vector is (1/e,0).
    zero('components:first',(W**e/e).subs(x,0)-s.Rational(1,e))
    zero('components:second',(W**e/e).subs(y,-x**(-e)))
    # Explicit sufficiency for every tested f divisible by p^e.
    for j in range(4):
        zero('annihilator:sufficiency',jac(P,H*P**j)-P**(e+j))
    # Multiplication-matrix trace oracle for z^e=e*v, independent of roots of unity.
    Z=s.zeros(e)
    for j in range(e-1): Z[j+1,j]=1
    Z[0,e-1]=e*v
    for j in range(-e,2*e+1):
        expected=e*(e*v)**(j//e) if j%e==0 else 0
        zero('different:trace',s.trace(Z**j)-expected)
    # Dual basis to z^i is 1/e for i=0 and z^(e-i)/(e^2*v) for i>0.
    for i in range(e):
        dual=s.eye(e)/e if i==0 else Z**(e-i)/(e**2*v)
        for j in range(e):
            zero('different:trace dual',s.trace(Z**j*dual)-int(i==j))
    # Taylor approximants around p=1, checked by integer convolution independently.
    for n in range(7):
        a=[(-1)**j*math.comb(e+j-1,j) for j in range(n+1)]
        b=[math.comb(e,j) for j in range(e+1)]
        conv=[sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b))
              for k in range(e+n+1)]
        check('goodjets:integer convolution',conv[:n+1]==[1]+[0]*n)
        check('goodjets:first error',conv[n+1]==(-1)**n*math.comb(e+n,n+1))
        T=sum(s.Integer(a[j])*(p-1)**j for j in range(n+1))
        zero('goodjets:polynomial remainder',s.rem(p**e*T-1,(p-1)**(n+1),p))
    # Hermite CRT at exceptional P=0, checked univariately and by native Jacobian.
    for n in range(1,5):
        f,E=hermite(e,n)
        fnext,_=hermite(e,n+1)
        zero('badjets:coherent completion',poly_rem(fnext-f,u**n*(u-1)**n))
        zero('badjets:selector zero',poly_rem(E-1,u**n))
        zero('badjets:selector one',poly_rem(E,(u-1)**n))
        rem=op(e,f)-1
        zero('badjets:both components',poly_rem(rem,u**n*(u-1)**n))
        zero('badjets:finite end leading',f.subs(u,0)+s.Rational(1,e))
        check('badjets:not Keller',rem!=0)
        # Independent coefficient oracle for L_e(sum a_k u^k).
        coeff=s.Poly(f,u)
        cc={i:Fraction(int(c.p),int(c.q)) for (i,),c in coeff.terms()}
        oracle={}
        for k,c in cc.items():
            oracle[k]=oracle.get(k,Fraction())-(e+k)*c
            oracle[k+1]=oracle.get(k+1,Fraction())+(e+k+1)*c
        for k in range(s.degree(f,u)+2):
            zero('badjets:coefficient oracle',s.Poly(op(e,f),u).nth(k)-s.Rational(oracle.get(k,0)))
        if e<=4 and n<=3:
            Q=y*f.subs(u,W)
            zero('badjets:native derivative',jac(P,Q)-op(e,f).subs(u,W))
            zero('badjets:native quotient',s.rem(s.Poly(jac(P,Q)-1,x,y),s.Poly(P**n,x,y)).as_expr())
            expansion=s.Poly(s.expand(Q.subs(sub,simultaneous=True)),z)
            for j in range(e): zero('badjets:lower end coefficients',expansion.nth(j))
            zero('badjets:exact end index',expansion.nth(e)-s.Rational(1,e))
    # Any prescribed finite base scheme, including P=0, via scalar CRT.
    for n in range(1,4):
        b1=(p-1)**n*(p+2)**2
        a=s.expand(b1*s.invert(b1,p**n)) # 1 at 0, 0 along b1
        T=s.invert(p**e,b1)
        f,_=hermite(e,n)
        # J(q_bad) depends on u. CRT combines with J(H*T)=p^e*T.
        Jmix=s.expand(a*op(e,f)+(1-a)*p**e*T)
        zero('baseCRT:nonzero fibres',s.rem(Jmix-1,b1,p))
        # At P=0 the native relation u-1=x^e*y forces bad remainder divisible P^n.
        zero('baseCRT:zero coefficient selector',s.rem(a-1,p**n,p))
        C=s.expand(a+(1-a)*p**e*T)
        zero('baseCRT:leading coefficient',s.rem(C-1,p**n*b1,p))
        check('baseCRT:nonzero leading coefficient',C!=0)

# Riemann-Hurwitz: enumerate integer solutions only as a regression of the inequality.
solutions=[]
for g in range(5):
    for degree in range(1,12):
        for poles in range(1,degree+1):
            if 2*g-2 == -degree-poles: solutions.append((g,degree,poles))
check('RH:FE arithmetic',solutions==[(0,1,1)])
for e in range(1,12):
    check('RH:model defect', (e-1)==e+1-2)
    if e>1:
        for valuation in range(-12,13):
            check('pullback:valuation obstruction',e*valuation!=-1)

# Four identities independently on nontrivial Keller controls.
for n in range(1,5):
    for k in (1,2,3):
        kap=s.Rational(3,2)
        P=x+y**n; Q=kap*y+P**k
        B=(V-U**k)/kap; A=U-B**n
        zero('inverse:Jacobian',jac(P,Q)-kap)
        zero('inverse:left x',A.subs({U:P,V:Q},simultaneous=True)-x)
        zero('inverse:left y',B.subs({U:P,V:Q},simultaneous=True)-y)
        zero('inverse:right P',P.subs({x:A,y:B},simultaneous=True)-U)
        zero('inverse:right Q',Q.subs({x:A,y:B},simultaneous=True)-V)

result={
 'status':'PASS', 'assertions':sum(counts.values()), 'groups':dict(sorted(counts.items())),
 'python':platform.python_version(), 'sympy':s.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Exact finite regression; all-index statements require the accompanying written proofs. Not an FE proof, counterexample, independent review or repository-wide gate.'
}
print(json.dumps(result,indent=2))
