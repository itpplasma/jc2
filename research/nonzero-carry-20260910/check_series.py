#!/usr/bin/env python3
"""Direct rational Laurent-series checks; independent of the carry compiler."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import random

COUNTS=Counter()

def check(group, statement):
    if not statement: raise AssertionError(group)
    COUNTS[group]+=1

def clean(a):
    a=list(map(Q,a))
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def add(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return clean(c)

def times(a,c): return clean([c*x for x in a])

def mul(a,b,cap=None):
    n=len(a)+len(b)-1
    if cap is not None: n=min(n,cap+1)
    out=[Q(0)]*n
    for i,x in enumerate(a):
        if not x: continue
        for j,y in enumerate(b[:max(n-i,0)]):
            if y: out[i+j]+=x*y
    return clean(out)

def power(a,n):
    out=[Q(1)]
    while n:
        if n&1: out=mul(out,a)
        a=mul(a,a);n//=2
    return out

def coeff(a,i): return a[i] if 0<=i<len(a) else Q(0)

def series(B,r,N,binomial=False):
    if N<0: return []
    if B[0]!=1: raise ValueError('constant coefficient must be one')
    alpha=Q(r,6)
    out=[Q(1)]+[Q(0)]*N
    if not binomial:
        nz=[(j,b) for j,b in enumerate(B) if j and b]
        for k in range(1,N+1):
            out[k]=sum((((alpha+1)*j-k)*b*out[k-j]
                         for j,b in nz if j<=k),Q(0))/k
        return out
    U=list(B);U[0]=Q(0)
    first=next((j for j,b in enumerate(U) if b),N+1)
    term=[Q(1)];c=Q(1)
    for j in range(1,N//first+1):
        term=mul(term,U,N);c=c*(alpha-j+1)/j
        for k,b in enumerate(term):out[k]+=c*b
    return out

def tails(D,R,a,N,binomial=False):
    beta=len(D)-1;A=add(power(D,6),R)
    check('input_degrees',len(A)-1==6*beta and A[-1]==1)
    rev=list(reversed(A));out=[Q(0)]*N
    for r,c in a.items():
        if not c or r in (0,6):continue
        h=series(rev,r,N+r*beta,binomial)
        for ell in range(1,N+1):out[ell-1]+=c*coeff(h,ell+r*beta)
    return out

def original_blocks(L,E,a):
    # Written independently as the six individual rational-function numerators.
    val=lambda r:a.get(r,Q(0))
    l2=mul(L,L);ee=mul(E,E);le=mul(L,E)
    F1=add(add(add(times(E,Q(5,6)*val(5)),times(l2,Q(3,8))),times(L,Q(2,3)*val(4))),[val(-1)])
    F2=add(add(add(add(times(le,Q(3,4)),times(E,Q(2,3)*val(4))),times(l2,Q(2,9)*val(8))),times(L,val(3)/2)),[val(-2)])
    F3=add(add(add(add(add(times(ee,Q(3,8)),times(le,Q(4,9)*val(8))),times(E,val(3)/2)),times(l2,Q(7,72)*val(7))),times(L,val(2)/3)),[val(-3)])
    F4=add(add(add(add(times(ee,Q(2,9)*val(8)),times(le,Q(7,36)*val(7))),times(E,val(2)/3)),times(L,val(1)/6)),[val(-4)])
    F5=add(add(add(times(ee,Q(7,72)*val(7)),times(E,val(1)/6)),times(l2,-Q(5,72)*val(5))),[val(-5)])
    return [F1,F2,F3,F4,F5]

def scaled_negative_polynomial(D,T,j):
    Dj=power(D,j);out=[Q(0)]*(len(Dj)-1)
    for i,c in enumerate(Dj):
        if c:
            for ell in range(1,min(i,len(T))+1):out[i-ell]+=c*T[ell-1]
    return clean(out)

rng=random.Random(202609102101)
for beta,s in ((3,1),(5,2),(7,3),(9,4),(11,5)):
    k=3*s-beta
    D=[Q(rng.randrange(-2,3)) for _ in range(beta)]+[Q(1)]
    L=[Q(rng.randrange(-2,3)) for _ in range(s)]+[Q(1)]
    H=[Q(rng.randrange(-2,3)) for _ in range(k)]+[Q(2)]
    a={r:Q(rng.choice((-3,-2,-1,1,2,3)),rng.randrange(1,4)) for r in range(-5,10)}
    a[9]=Q(1);u=a[5]
    E=add(add(add(times(mul(L,L),-Q(9,20)/u),times(L,-Q(4,5)*a[4]/u)),[-Q(6,5)*a[-1]/u]),times(H,-Q(6,5)/u))
    R=add(mul(L,D),E)
    T=tails(D,R,a,5*beta)
    F=original_blocks(L,E,a)
    check('first_block',F[0]==times(H,-1))
    expected=[Q(0)]
    for i,Fi in enumerate(F,1):expected=add(expected,mul(Fi,power(D,5-i)))
    check('full_fifth_polynomial_part',scaled_negative_polynomial(D,T,5)==expected)
    if beta<=5:
        check('independent_binomial_oracle',T==tails(D,R,a,5*beta,True))
# Preserve the full scalar survivor exactly, beyond 2s<beta.
D=[Q(1),Q(0),Q(1)];R=[Q(0),Q(0),Q(0),Q(1)]
a={9:Q(1),**{r:-Q(3,8*r) for r in range(1,6)},-1:Q(9,8),-2:-Q(9,8),-3:Q(3,8),-4:-Q(1,192),-5:Q(1,192)}
T=tails(D,R,a,11)
check('genuine_scalar_boundary_control',T==[Q(0)]*10+[Q(1,16)])
check('genuine_scalar_boundary_control',T==tails(D,R,a,11,True))
# Case beta9: first-two-block solution with an actually nonzero next carry.
D=list(map(Q,['-1/8','5/2','-3/2','3','5/2','-3/4','3','0','0','1']))
L=[Q(0),Q(1),Q(0),Q(0),Q(1)];H=[Q(0)]*3+[Q(3,4)]
E=add(mul(L,L),times(H,Q(8,3)));R=add(mul(L,D),E)
T9=tails(D,R,{9:Q(1),8:-Q(81,32),5:-Q(9,20)},52)
# Case beta11: independent partial solution with W=(243/2)t^3.
D=[Q(0)]*12
for i,x in {11:1,7:-9,5:15,3:27,1:-45}.items():D[i]=Q(x)
L=[Q(0)]*6;L[5]=Q(1);L[1]=Q(-3)
H=[Q(0)]*4+[Q(9,2)];E=add(times(mul(L,L),Q(6)),times(H,Q(16)))
R=add(mul(L,D),E);T11=tails(D,R,{9:Q(1),5:-Q(3,40)},64)
records=[]
for beta,T in ((9,T9),(11,T11)):
    first=next(((i+1,x) for i,x in enumerate(T) if x),None)
    check('partial_control_not_survivor',first is not None)
    records.append({'beta':beta,'first_nonzero_tail':first[0],'coefficient':str(first[1]),'status':'partial block control; not scalar survivor'})
result={'status':'PASS','checks':sum(COUNTS.values()),'groups':dict(sorted(COUNTS.items())),
        'partial_controls':records,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'finite exact series controls and polynomial-part checks, not all-degree proof or independent review'}
print(json.dumps(result,sort_keys=True,indent=2))
