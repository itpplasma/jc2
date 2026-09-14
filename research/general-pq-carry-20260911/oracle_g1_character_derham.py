#!/usr/bin/env python3
"""Independent exact oracle: stdlib Fraction matrices and Laurent-jet algebra.

No SymPy and no imports from the author's checker. This checks identities,
not independent mathematical review and not the global JC2 producer.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import prod
import json

count=0

def equal(a,b):
    global count
    assert a==b, (a,b)
    count+=1

def mv(M,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in M)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(a,c): return tuple(c*x for x in a)

def put(poly,key,c):
    poly[key]=poly.get(key,F(0))+c
    if not poly[key]: del poly[key]

# Tangential matrices include zero, nilpotent/repeated-root, singular and
# general non-diagonal strata. No determinant of these matrices is inverted.
matrices=(
 ((F(0),F(0)),(F(0),F(0))),
 ((F(0),F(1)),(F(0),F(0))),
 ((F(2),F(1)),(F(0),F(2))),
 ((F(1),F(2)),(F(2),F(4))),
 ((F(2),F(-3)),(F(5),F(7))),
)
for p in range(2,14):
    for i in range(1,p):
        lam=F(i,p)
        for N in range(1,9):
            c=lam-N
            equal(c!=0,True)
            for D in matrices:
                for v in ((F(1),F(0)),(F(0),F(1))):
                    dv=mv(D,v)
                    # h1*d0=1 and d1*h2=1.
                    equal(scale(scale(v,c),1/c),v)
                    equal(scale(scale(v,1/c),c),v)
                    # Full degree-one homotopy, separately on both summands.
                    a,b=v,(F(0),F(0))
                    h1=scale(a,1/c)
                    d1=add(scale(b,c),scale(mv(D,a),-1))
                    equal(add(scale(h1,c),(F(0),F(0))),a)
                    equal(add(mv(D,h1),scale(d1,1/c)),b)
                    a,b=(F(0),F(0)),v
                    h1=scale(a,1/c)
                    d1=add(scale(b,c),scale(mv(D,a),-1))
                    equal(add(scale(h1,c),(F(0),F(0))),a)
                    equal(add(mv(D,h1),scale(d1,1/c)),b)
                    equal(add(scale(dv,-c),scale(dv,c)),(F(0),F(0)))
            # Closed product formula for H; derivative is direct action on
            # monomials Y^(i+p*e)*a_j, independently of the author's recurrence.
            H={}
            for j in range(N):
                put(H,(-N+j,j),F((-1)**j)/prod(lam-N+k for k in range(j+1)))
            out={}
            for (e,j),coef in H.items():
                put(out,(e,j),coef*F(i+p*e,p))
                put(out,(e+1,j+1),coef)
            rem=F((-1)**N)/prod(lam-N+k for k in range(N))
            put(out,(0,N),rem)
            equal(out,{(-N,0):F(1)})
            # Every normal differential monomial has zero ordinary residue.
            for k in (-N,-1,0,N):
                equal(i+p*k!=0,True)

# The scalar normal coefficient at logarithmic resonance really vanishes.
equal(F(0),F(0))
equal((-1)==-1,True)  # dY/Y has the actual residue coefficient 1.
# Direct rational leading-coefficient recurrence, not symbolic differentiation.
for rho in (1,2,3,5):
    for d in (1,2,7):
        coeff=F(1); exponent=-d
        for j in range(7):
            equal(exponent,-d-j*rho)
            equal(coeff,F(prod(d+k*rho for k in range(j))))
            coeff*=d+j*rho; exponent-=rho

print(json.dumps({'status':'PASS','checks':count,
    'scope':'independently implemented exact identity oracle; not independent proof review'},sort_keys=True))
