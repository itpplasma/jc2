#!/usr/bin/env python3
"""Exact finite regressions for the terminal mate resonance author theorem.
The universal statement is proved in the companion note, not by these tests.
"""
from __future__ import annotations
import json
from math import gcd
import sympy as sp

t, v = sp.symbols('t v')

def jac(p, q):
    return sp.expand(sp.diff(p,t)*sp.diff(q,v)-sp.diff(p,v)*sp.diff(q,t))

def weighted_monomials(weight: int, r: int, b: int):
    if weight < 0:
        return []
    return [(i,j) for i in range(weight//r+1)
            for j in range(weight//b+1) if r*i+b*j == weight]

def homogeneous_solvable(r: int, b: int, h: int):
    src=weighted_monomials(r*(h-b+1)+b,r,b)
    dst=weighted_monomials(r*h,r,b)
    P=v**r+2*t**b
    cols=[]
    for i,j in src:
        image=sp.Poly(jac(P,t**i*v**j),t,v)
        cols.append([image.coeff_monomial(t**k*v**l) for k,l in dst])
    A=sp.Matrix(len(dst),len(src),lambda i,j:cols[j][i])
    target=sp.Matrix([int(k==h and l==0) for k,l in dst])
    return A.rank()==A.row_join(target).rank()

def primitive(r: int, b: int, m: int, lam=sp.Rational(2), c=sp.Rational(1)):
    n=b*m
    coeff=c/(lam*b)
    out=coeff*t**n*v
    for j in range(1,m+1):
        coeff=sp.cancel(coeff*r*(m-j+1)/(lam*(r*j+1)))
        out+=coeff*t**(n-b*j)*v**(r*j+1)
    return sp.expand(out)

def main():
    counts={'weighted_linear_systems':0,'exact_resonant_primitives':0,
            'deformed_resonant_controls':0,'pole_controls':0}
    for r in range(2,7):
        for b in range(1,7):
            for h in range(0,19):
                assert homogeneous_solvable(r,b,h)==((h+1)%b==0),(r,b,h)
                counts['weighted_linear_systems']+=1
            for m in range(4):
                q=primitive(r,b,m)
                h=b*(m+1)-1
                p=v**r+2*t**b
                assert jac(p,q)==t**h
                counts['exact_resonant_primitives']+=1
    for r,b,m in [(2,1,2),(2,3,1),(3,2,1),(3,4,0)]:
        z=v+t**(b+1)
        p=sp.expand(z**r+2*t**b)
        q=sp.expand(primitive(r,b,m).subs(v,z))
        assert jac(p,q)==t**(b*(m+1)-1)
        counts['deformed_resonant_controls']+=1
    for r,b,n in [(2,3,1),(3,2,2),(4,5,3)]:
        p=v**r+2*t**b+t**(b+1)*v
        q=t**(-n)*(v+1)**2
        image=jac(p,q)
        assert sp.expand(sp.expand(image*t**(n+1)).subs(t,0)-n*r*v**(r-1)*(v+1)**2)==0
        counts['pole_controls']+=1
    canonical=[]
    for a,b,k,r in [(3,2,2,2),(2,3,2,2),(2,9,10,2),(2,1,2,2),(1,1,2,2)]:
        h=a*k+b-a-1
        canonical.append({'a':a,'b':b,'k':k,'r':r,'h':h,
                          'resonance':(h+1)%b==0,
                          'primitive_equivalence':(k-1)%b==0})
        if gcd(a,b)==1:
            assert ((h+1)%b==0)==((k-1)%b==0)
    print('PASS exact terminal mate resonance controls; author theorem review pending')
    print(json.dumps({'counts':counts,'canonical_controls':canonical},indent=2))

if __name__=='__main__':
    main()
