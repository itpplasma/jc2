#!/usr/bin/env python3
"""BP22 scalar identity regression; not geometry or proof review."""
from fractions import Fraction as F
import random

def slack(e,j,I,b,w,d,L):
    mu=1+sum(e)+sum(a*x for a,x in zip(I,j))-L
    n=[mu-sum(bb*x for bb,x in zip(row,e))-dd for row,dd in zip(b,d)]
    Lam=sum(w,F(0))
    s=[sum(ww*row[i] for ww,row in zip(w,b))-1-I[i] for i in range(len(e))]
    Q=sum(a*(x-1-y) for a,x,y in zip(I,e,j))
    return (1-Lam)*mu+sum(I)+Q+L+sum(a*x for a,x in zip(s,e))+sum(ww*(nn+dd) for ww,nn,dd in zip(w,n,d))

rng=random.Random(220921)
for _ in range(10000):
    h=rng.randint(1,5); t=rng.randint(1,5)
    e=[rng.randint(1,7) for _ in range(h)]
    j=[rng.randrange(x) for x in e]
    I=[rng.randint(0,4) for _ in range(h)]
    b=[[rng.randint(0,4) for _ in range(h)] for _ in range(t)]
    w=[F(rng.randint(-2,4),rng.randint(1,5)) for _ in range(t)]
    d=[rng.randint(0,8) for _ in range(t)]
    L=rng.randint(0,sum(a*x for a,x in zip(I,j)))
    assert slack(e,j,I,b,w,d,L)==1
for e in range(2,101):
    assert slack([e],[e-1],[1],[[2],[1]],[F(1),F(0)],[0,e-1],0)==1
print("PASS_EXACT_SCALAR_REGRESSION total=10106 scope=algebra_only")
