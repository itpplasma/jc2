#!/usr/bin/env python3
"""Exact checks for the continuation. Checks are not universal proofs."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s
q,w,r,t,u=s.symbols('q w r t u')
z=2*w-1
GB=s.groebner([w*w-w-q*q*r],w,r,q,domain=s.QQ)
def red(f):
    return s.expand(GB.reduce(s.expand(f))[1])
def bracket(f,g):
    return red(q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
      +z*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
      +2*q*r*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)))
def terms(f):
    return {m:c for m,c in s.Poly(red(f),q,r,w).terms() if m!=(0,0,0)}
def wedge(f,g):
    out={}
    for a,ca in terms(f).items():
        for b,cb in terms(g).items():
            if a==b: continue
            key=(a,b) if a<b else (b,a)
            out[key]=out.get(key,0)+(ca*cb if a<b else -ca*cb)
    return {k:v for k,v in out.items() if v}
def add(*vectors):
    out={}
    for v in vectors:
        for k,c in v.items():out[k]=out.get(k,0)+c
    return {k:s.expand(v) for k,v in out.items() if v}
def scale(c,v):return {k:c*x for k,x in v.items()}
def project(v,M):
    return {k:c for k,c in v.items() if all(sum(m)<=M for m in k)}
def square(v):
    out={}
    for a,ca in v.items():
        for b,cb in v.items():
            ix=a+b
            if len(set(ix))<4:continue
            inv=sum(ix[i]>ix[j] for i in range(4) for j in range(i+1,4))
            key=tuple(sorted(ix))
            out[key]=out.get(key,0)+(-1)**inv*ca*cb
    return {k:s.expand(c) for k,c in out.items() if c}
results={}
count=0
for N in range(1,9):
    c=(-1)**(N+1)*(2*N+1)*s.binomial(2*N,N)
    h=c*(q*q*r)**N
    G=z/2*sum((-1)**(k+1)*s.binomial(2*k,k)*q**(2*k-2)*r**k for k in range(1,N+1))
    sigma=add(scale(-2,wedge(h*z*r,q)),scale(-1,wedge(h*q*z,r)),scale(4,wedge(h*q*r,w)))
    bs=-2*bracket(h*z*r,q)-bracket(h*q*z,r)+4*bracket(h*q*r,w)
    assert red(bs-h)==0
    assert red(bracket(q,G)-bs-1)==0
    xi=add(wedge(q,G),scale(-1,sigma))
    for M in range(0,3*N+1):
        assert project(xi,M)==project(wedge(q,G),M)
        assert square(project(xi,M))=={}
        count+=1
results['exact_linear_solutions_and_window_pluecker_checks']=count
# Same top weight ratio (1,m), arbitrary finite-end ramification.
for n in range(2,6):
    for b in range(1,5):
        for m in range(1,5):
            F=q**b*w
            G=F**m+q**(-(b+n-1))/s.Integer(b+n-1)
            br=q**n*(s.diff(F,q)*s.diff(G,w)-s.diff(F,w)*s.diff(G,q))
            assert s.cancel(br-1)==0
            assert s.cancel(G.subs({q:1/t,w:u*t**b})-u**m-t**(b+n-1)/s.Integer(b+n-1))==0
results['local_weight_ramification_controls']=4*4*4
print(json.dumps(results,indent=2))
Path(__file__).with_name('verification.json').write_text(json.dumps(results,indent=2)+'\n')
