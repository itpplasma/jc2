#!/usr/bin/env python3
"""Exact checks for AS and faithful restricted-power statements, not universal proofs."""
from __future__ import annotations
import hashlib, json, math
from collections import defaultdict
from pathlib import Path
import sympy as s
x,y,z,a,b,c,alpha,beta,gamma,d,lam,t=s.symbols('x y z a b c alpha beta gamma d lam t')
h=1+x*y
T=s.Matrix([h**3*z+y**2*h*(4+3*x*y),y+3*x*h**2*z+3*x*y**2*(4+3*x*y),2*x-3*x*x*y-x**3*z])
n=0
def eq(f):
    global n
    assert s.cancel(s.expand(f))==0, s.factor(f)
    n+=1

eq(T.jacobian([x,y,z]).det()+2)
for pt in [(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),(-1,s.Rational(3,2),s.Rational(13,2))]:
    for val,want in zip(T.subs(dict(zip([x,y,z],pt))),[-s.Rational(1,4),0,0]):eq(val-want)
tau=y+1/x
g=c*t**3-2*t*t+b*t-2*a
eq(g.subs({a:T[0],b:T[1],c:T[2],t:tau},simultaneous=True))
eq(s.diff(g,t).subs({a:T[0],b:T[1],c:T[2],t:tau},simultaneous=True)-2/x)
H=alpha*T[0]+beta*T[1]+gamma*T[2]
A=s.diff(H,z); B=H.subs(z,0)
eq(A-(alpha*h**3+3*beta*x*h*h-gamma*x**3))
eq(A-x**3*(alpha*tau**3+3*beta*tau**2-gamma))
eq(H-((gamma-alpha*tau**3-3*beta*tau**2)*T[2]+alpha*tau**2+4*beta*tau+(alpha*tau+2*beta)/x))
eq(B.subs({y:lam-1/x,gamma:alpha*lam**3+3*beta*lam**2},simultaneous=True)-(alpha*lam**2+4*beta*lam+(alpha*lam+2*beta)/x))
eq(B.subs({x:0,alpha:0})-beta*y)
eq(A.subs(gamma,4*beta**3/alpha**2)-alpha*(h+2*beta*x/alpha)**2*(h-beta*x/alpha))
for val,want in zip(T.subs(x,0),[z+4*y*y,y,0]):eq(val-want)
r,q=s.symbols('r q')
eq((z+4*y*y).subs({y:q,z:r-4*q*q},simultaneous=True)-r)
eq(y.subs({y:q,z:r-4*q*q},simultaneous=True)-q)
# Positive plane composition, all four inverse equations, and its exact dual frame.
P=x+y*y; Q=y+P**3
Y=q-r**3; X=r-Y**2
eq(s.det(s.Matrix([P,Q]).jacobian([x,y]))-1)
for f,want in [(X,x),(Y,y)]:eq(f.subs({r:P,q:Q},simultaneous=True)-want)
for f,want in [(P,r),(Q,q)]:eq(f.subs({x:X,y:Y},simultaneous=True)-want)
D1=lambda f:s.diff(Q,y)*s.diff(f,x)-s.diff(Q,x)*s.diff(f,y)
D2=lambda f:-s.diff(P,y)*s.diff(f,x)+s.diff(P,x)*s.diff(f,y)
eq(D1(P)-1);eq(D1(Q));eq(D2(P));eq(D2(Q)-1)
for f in [x,y]:eq(D1(D2(f))-D2(D1(f)))
# Faithful A1 PBW: (x^i p^j)(x^k p^l); never use action on k[x].
def mul(u,v,p):
    out=defaultdict(int)
    for (i,j),a0 in u.items():
        for (k,l),b0 in v.items():
            for r0 in range(min(j,k)+1):
                out[(i+k-r0,j+l-r0)]+=a0*b0*math.comb(j,r0)*math.factorial(k)//math.factorial(k-r0)
    return {e:v%p for e,v in out.items() if v%p}
def pw(u,k,p):
    out={(0,0):1}
    for _ in range(k):out=mul(out,u,p)
    return out
for p in [2,3,5,7]:
    for m in [0,1,2]:
        actual=pw({(m,1):1},p,p)
        expected={(m*p,p):1}
        restricted=1
        for j in range(p):restricted=restricted*(1+j*(m-1))%p
        exp=1+p*(m-1)
        if restricted:
            assert exp>=0
            expected[(exp,1)]=restricted
        assert actual==expected,(p,m,actual,expected)
        n+=1
result={"status":"pass","assertions":n,"coefficient_field":"Q and exact prime fields; full PBW products","scope":"AS polynomial identities, original negative control, triangular positive control, four inverses, faithful restricted p-powers","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"universal_proof":"written paper, not finite checks","independent_review":False}
print(json.dumps(result,indent=2))
