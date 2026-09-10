#!/usr/bin/env python3
"""Exact rational controls for the p=6,q=9 denominator-block paper proofs.

No sampling result is an all-degree proof. The two power oracles use
respectively the differential recurrence and finite binomial expansion.
Only Python's standard library is needed. No external code was imported.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import hashlib
import json
import random

RNUM = tuple(r for r in range(-5, 10) if r not in (0, 6))
COUNTS = {}

def check(group, condition):
    if not condition:
        raise AssertionError(group)
    COUNTS[group] = COUNTS.get(group, 0) + 1

def trim(a):
    a = list(map(Q, a))
    while len(a)>1 and not a[-1]:
        a.pop()
    return a

def add(a,b):
    c = [Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i] += x
    for i,x in enumerate(b): c[i] += x
    return trim(c)

def scale(a,c): return trim([x*c for x in a])

def mul(a,b,limit=None):
    n=len(a)+len(b)-1
    if limit is not None: n=min(n,limit+1)
    c=[Q(0)]*n
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:max(0,n-i)]):
                if y: c[i+j]+=x*y
    return trim(c)

def power(a,n,limit=None):
    if n<0: raise ValueError('nonnegative integer polynomial exponent required')
    r=[Q(1)]
    while n:
        if n&1: r=mul(r,a,limit)
        a=mul(a,a,limit); n//=2
    return r

def divmod_poly(a,b):
    a=trim(a); b=trim(b)
    if b==[0]: raise ZeroDivisionError('zero polynomial')
    q=[Q(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b); c=a[-1]/b[-1]; q[k]+=c
        for j,x in enumerate(b): a[k+j]-=c*x
        a=trim(a)
    return trim(q),a

def coefficient(a,j): return a[j] if 0<=j<len(a) else Q(0)

def compose(a,b):
    c=[Q(0)]
    for x in reversed(a): c=add(mul(c,b),[x])
    return c

def series_power(b,alpha,N,method='recurrence'):
    if b[0]!=1: raise ValueError('series must have constant term one')
    if N<0: return []
    alpha=Q(alpha)
    if method=='recurrence':
        h=[Q(1)]+[Q(0)]*N
        nz=[(j,x) for j,x in enumerate(b[1:],1) if x]
        for k in range(1,N+1):
            h[k]=sum((((alpha+1)*j-k)*x*h[k-j]
                      for j,x in nz if j<=k),Q(0))/k
        return h
    if method!='binomial': raise ValueError('unknown series oracle')
    u=list(b);u[0]=Q(0)
    v=next((i for i,x in enumerate(u) if x),N+1)
    h=[Q(1)]+[Q(0)]*N; term=[Q(1)]; c=Q(1)
    for j in range(1,N//v+1):
        term=mul(term,u,N);c=c*(alpha-j+1)/j
        for k,x in enumerate(term): h[k]+=c*x
    return h

def tail_columns(D,R,N,method='recurrence'):
    beta=len(D)-1
    A=add(power(D,6),R)
    if len(A)!=6*beta+1 or A[-1]!=1: raise ValueError('invalid monic A')
    rev=list(reversed(A)); result={}
    for r in RNUM:
        h=series_power(rev,Q(r,6),N+r*beta,method)
        result[r]=[coefficient(h,l+r*beta) for l in range(1,N+1)]
    return result

def tails(D,R,params,N,method='recurrence'):
    columns=tail_columns(D,R,N,method)
    return [sum((params.get(r,0)*columns[r][l] for r in RNUM),Q(0))
            for l in range(N)]

def rational_coeff(numer,D,k,exp):
    """Coefficient t**exp in numer(t)/D(t)**k at infinity, k>=0."""
    beta=len(D)-1
    maxj=len(numer)-1-k*beta-exp
    h=series_power(list(reversed(D)),Q(-k),maxj)
    return sum((x*coefficient(h,i-k*beta-exp)
                for i,x in enumerate(numer)),Q(0))

def first_band_identity(D,R,params):
    beta=len(D)-1;N=6*beta-1
    T=tails(D,R,params,N);b=power(D,5)
    lam,E=divmod_poly(R,D)
    if len(lam)>1: raise ValueError('R degree exceeds beta')
    lam=lam[0]; e0=E[0]
    factor=add(add(scale(D,2*lam),E),[e0])
    correction=Q(0)
    for ell in range(1,beta):
        V=[Q(0)]+[D[j+ell] for j in range(1,beta-ell+1)]
        kell=rational_coeff(mul(V,factor),D,2,1-beta)
        correction+=kell*T[ell-1]/12
    residual=T[-1]+sum((b[i]*T[beta-2+i]
                        for i in range(5*beta)),Q(0))+correction
    check('first_band_cofactor',residual==0)
    return T

def blocks(L,E,a):
    F1=add(add(add(scale(E,Q(5,6)*a.get(5,0)),
                      scale(L,Q(2,3)*a.get(4,0))),[a.get(-1,0)]),
           scale(power(L,2),Q(3,8)))
    F2=add(add(add(add(scale(E,Q(2,3)*a.get(4,0)),
                          scale(L,Q(1,2)*a.get(3,0))),[a.get(-2,0)]),
                  scale(mul(L,E),Q(3,4))),
           scale(power(L,2),Q(2,9)*a.get(8,0)))
    F3=add(add(add(add(add(scale(E,Q(1,2)*a.get(3,0)),
                              scale(L,Q(1,3)*a.get(2,0))),[a.get(-3,0)]),
                      scale(power(E,2),Q(3,8))),
                  scale(mul(L,E),Q(4,9)*a.get(8,0))),
           scale(power(L,2),Q(7,72)*a.get(7,0)))
    return F1,F2,F3

def main():
    rng=random.Random(20260910)
    for beta in (2,3,4,5,6,9,11):
        for case in range(3):
            D=[Q(rng.randrange(-2,3)) for _ in range(beta)]+[Q(1)]
            delta=(0,beta//2,beta)[case]
            R=[Q(rng.randrange(-2,3)) for _ in range(delta)]+[Q(case+1)]
            a={r:Q(rng.randrange(-3,4),rng.randrange(1,4)) for r in RNUM};a[9]=Q(1)
            T=first_band_identity(D,R,a)
            if beta<=4:
                check('independent_binomial',T==tails(D,R,a,len(T),'binomial'))
    # A genuine scalar survivor outside the first-band theorem, not a Keller map.
    D=[Q(1),Q(0),Q(1)]; R=[Q(0),Q(0),Q(0),Q(1)]
    a={9:Q(1),**{r:-Q(3,8*r) for r in range(1,6)},
       -1:Q(9,8),-2:-Q(9,8),-3:Q(3,8),-4:-Q(1,192),-5:Q(1,192)}
    T=tails(D,R,a,11)
    check('scalar_survivor',T==[Q(0)]*10+[Q(1,16)])
    check('scalar_survivor_binomial',T==tails(D,R,a,11,'binomial'))
    # Second band: force the entire first block to zero, then inspect its obstruction.
    for beta,s in ((4,1),(5,1),(7,2),(9,2),(10,3),(11,3)):
        D=[Q(rng.randrange(-2,3)) for _ in range(beta)]+[Q(1)]
        L=[Q(rng.randrange(-2,3)) for _ in range(s)]+[Q(2)]
        a={r:Q(rng.randrange(-2,3)) for r in RNUM};a[9]=Q(1);a[5]=Q(3)
        E=scale(add(add(scale(L,Q(2,3)*a[4]),[a[-1]]),
                    scale(power(L,2),Q(3,8))),-Q(6,5)/a[5])
        R=add(mul(L,D),E); F1,F2,F3=blocks(L,E,a)
        T=tails(D,R,a,2*beta-3*s)
        check('second_band',F1==[0])
        check('second_band',all(x==0 for x in T[:-1]))
        check('second_band',T[-1]==Q(3,4)*L[-1]*E[-1]!=0)
    # First-resonance controls. They satisfy the first two blocks, not all tails.
    for sdeg in (1,2,3):
        L=[Q(1)] + [Q(0)]*(sdeg-1) + [Q(1)]
        D=add(power(L,3),scale(L,Q(5,2)))
        E=add(power(L,2),[Q(2)])
        R=add(mul(L,D),E)
        a={9:Q(1),5:-Q(9,20)}
        F1,F2,F3=blocks(L,E,a)
        H,_=divmod_poly(F2,D); J,_=divmod_poly(F3,D)
        check('first_resonance',H==[Q(3,4)])
        check('first_resonance',add(F1,H)==[0])
        check('first_resonance',add(F2,J)==mul(H,D))
        check('first_resonance',J==scale(L,Q(3,8)))
        T=tails(D,R,a,7*sdeg)
        check('first_resonance',all(x==0 for x in T[:-1]))
        check('first_resonance',T[-1]==Q(9,16))
    # Nonconstant carry H: the first two blocks cancel, the third cannot.
    for beta,sdeg in ((8,3),(11,4),(14,5),(19,7)):
        k=3*sdeg-beta
        L=[Q(0)]*(sdeg+1);L[sdeg]=Q(1);L[k]=Q(1)
        cube=power(L,3)
        check('next_band',all(x==0 for x in cube[:k]))
        D=add(cube[k:],scale(L,Q(5,2)))
        H=[Q(0)]*k+[Q(3,4)]
        E=add(power(L,2),scale(H,Q(8,3)))
        R=add(mul(L,D),E); a={9:Q(1),5:-Q(9,20)}
        F1,F2,F3=blocks(L,E,a); J,_=divmod_poly(F3,D)
        check('next_band',len(D)-1==beta and D[-1]==1)
        check('next_band',add(F1,H)==[0])
        check('next_band',add(F2,J)==mul(H,D))
        check('next_band',J==scale(mul(H,L),Q(1,2)))
        T=tails(D,R,a,4*beta-5*sdeg)
        check('next_band',all(x==0 for x in T[:-1]))
        check('next_band',T[-1]==Q(9,16))
    # Exact boundary falsifier: C1 holds, but J-H*q is a nonzero constant.
    L=[Q(-3),Q(0),Q(1)];H=[Q(0),Q(9,2)]
    E=add(scale(power(L,2),Q(6)),scale(H,Q(16)))
    D=add(add(power(L,3),[Q(27)])[1:],scale(L,Q(15)))
    R=add(mul(L,D),E);a={9:Q(1),5:-Q(3,40)}
    F1,F2,F3=blocks(L,E,a);J,_=divmod_poly(F3,D)
    check('nonzero_next_carry',add(F1,H)==[0])
    check('nonzero_next_carry',add(F2,J)==mul(H,D))
    check('nonzero_next_carry',add(J,scale(mul(H,L),-Q(3)))==[Q(243,2)])
    T=tails(D,R,a,12)
    check('nonzero_next_carry',T==[Q(0)]*11+[Q(729,2)])
    check('nonzero_next_carry',T==tails(D,R,a,12,'binomial'))
    out={'status':'PASS','checks':sum(COUNTS.values()),'groups':COUNTS,
         'scope':'exact finite controls; all-degree statements are the paper proofs',
         'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__':main()
