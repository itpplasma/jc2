#!/usr/bin/env python3
"""Independent literal replay of the requested X2 controls and native producer."""
import json, hashlib
from pathlib import Path
import sympy as s
from poisson import *
checks=[]
def zero(label,value):
    assert s.cancel(s.expand(value))==0,(label,value)
    checks.append(label)
def J(A,B): return s.diff(A,x)*s.diff(B,y)-s.diff(A,y)*s.diff(B,x)
# Exact four candidate records, independently decoded from the frozen JSON.
P=x*x*(y-1)/(3*y*y); Q=2*y*(y+2)/(3*x)
points=[(-s.Rational(30,49),-s.Rational(9,7)),(s.Rational(48,49),-s.Rational(18,7)),(s.Rational(80,49),s.Rational(6,7))]
A=s.Rational(4,27)*(y**3+3*y*y-4);B=s.Rational(2,9)*x*(y-1)*(y+2)
records=[('rational_degree_three_seed_slice',P,Q,points,False,True,True),
 ('normalized_rational_degree_three',3*P/2,Q,points,False,True,True),
 ('polynomialised_but_ramified',A,B,[(s.Rational(10,21),-s.Rational(9,7)),(-s.Rational(8,21),-s.Rational(18,7)),(s.Rational(40,21),s.Rational(6,7))],True,False,True),
 ('polynomial_automorphism_control',x+y**3,(x+y**3)**2+y,[(0,0),(1,0)],True,True,False)]
out=[]
for name,P,Q,pts,predpoly,predjac,predcollision in records:
    P,Q=s.cancel(P),s.cancel(Q)
    
    try:
        for v in (P,Q): s.Poly(v,x,y,domain=s.QQ)
        native=True
    except s.PolynomialError: native=False
    jac=s.factor(J(P,Q)); constant=not jac.free_symbols and jac!=0
    values=[tuple(s.cancel(v.subs({x:a,y:b})) for v in (P,Q)) for a,b in pts]
    collision=len(set(pts))>1 and len(set(values))==1
    assert (native,constant,collision)==(predpoly,predjac,predcollision)
    out.append({'name':name,'polynomial':native,'jacobian':str(jac),'collision':collision,'terminal':bool(native and constant and collision)})
for n in (2,4,6,8):
    D=1+x**n*y; qn=x*D; wn=s.expand(D**n)
    rn=s.expand(sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1)))
    zero(f'n={n}: defining relation',qn**n*rn-wn*(wn-1))
    zero(f'n={n}: J(q,w)',J(qn,wn)-n*qn**n)
    zero(f'n={n}: J(q,r)',J(qn,rn)-n*(2*wn-1))
    zero(f'n={n}: J(w,r)',J(wn,rn)-n*n*rn*qn**(n-1))
    for k,v in enumerate((qn,wn,rn)):
        zero(f'n={n}: native collision {k}',v.subs({x:1,y:0})-v.subs({x:-1,y:-2}))
    F=add(bracket(mono(1),parse(r*(2*w-1),n),n),scale(bracket(mono(0,0,1),mono(1,1),n),-s.Rational(6,n-1)))
    assert F==mono();checks.append(f'n={n}: sum of brackets, not a pair')
    # Relation is a Casimir: the ambient bracket kills it against q,w,r.
    R=q**n*r-w*(w-1)
    for z in (q,w,r):
        amb=(2*w-1)*(s.diff(R,q)*s.diff(z,r)-s.diff(R,r)*s.diff(z,q))+q**n*(s.diff(R,q)*s.diff(z,w)-s.diff(R,w)*s.diff(z,q))+n*r*q**(n-1)*(s.diff(R,w)*s.diff(z,r)-s.diff(R,r)*s.diff(z,w))
        zero(f'n={n}: Casimir against {z}',amb)
print(json.dumps({'status':'PASS','checks':checks,'candidate_controls':out,'sympy':s.__version__},indent=2))
