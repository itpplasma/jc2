#!/usr/bin/env python3
"""Exact necessary-cover audit for the marked C_(2,17)(T(2,5)), mu=10,e=5 cell.
The proof is in proof.md. These are author checks, not an independent review.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
import json

# Each tuple is (k,t,b,v) after all retained fillings, before the missing cap.
cable=[]
for k,t,b,v in product(range(6),range(1,9),range(5),range(12)):
    if 4*b+2*(t-1)+v != 5-k: continue
    # Actual S3 embedding: genus zero; the order-two cap forbids a second 2-cone.
    if b==0 and v==0: cable.append((k,t,b,v))
assert cable==[(1,3,0,0),(3,2,0,0),(5,1,0,0)]

# Raw Euler/root oracle, not the three-row table used in the written proof.
edge=[]
for L in range(1,11):
    q=gcd(L,3); n=L//q
    for r,a2,a5 in product(range(11),range(2),range(2)):
        degree=n*(q+r)
        if degree>10: continue
        lhs=1-F(a2,2)-F(4*a5,5)
        rhs=-F(3*(q+r),10)+r
        if lhs!=rhs: continue
        # x^2=y^5=h: prime-power-root criterion for a semiregular permutation.
        if any(n%p==0 and (q+r)%p!=0 for p in (2,5)): continue
        edge.append(dict(L=L,n=n,q=q,r=r,a2=a2,a5=a5,degree=degree))
assert [(a['L'],a['degree']) for a in edge]==[(1,1),(3,5),(7,7)]
assemblies=[]
for k,t,_,_ in cable:
    for es in product(edge,repeat=t):
        if sum(e['L'] for e in es)!=5+k: continue
        if sum(e['degree'] for e in es)!=10: continue
        if sum(e['r']*e['n'] for e in es)!=5-k: continue
        assemblies.append((k,es))
assert not assemblies

# Independent behavioral check: construct the locally surviving q=3 companion.
# Torus group <x,y|x^2=y^5>; h=1; meridian is x*y^(-2).
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def power(a,k):
    if k<0:
        inv=[0]*len(a)
        for i,j in enumerate(a): inv[j]=i
        return power(tuple(inv),-k)
    out=tuple(range(len(a)))
    while k:
        if k&1: out=mul(out,a)
        a=mul(a,a); k//=2
    return out
def cyc(a):
    left=set(range(len(a))); out=[]
    while left:
        j=min(left); c=[]
        while j in left: c.append(j);left.remove(j);j=a[j]
        out.append(c)
    return out
ident=tuple(range(5));y=(1,2,3,4,0)
local=[]
for x in permutations(range(5)):
    if power(x,2)!=ident or sorted(map(len,cyc(x)))!=[1,2,2]: continue
    mer=mul(x,power(y,-2))
    if sorted(map(len,cyc(mer)))==[1,1,3]:
        assert power(y,5)==power(x,2)==ident
        assert power(mer,3)==ident
        local.append(dict(x=x,y=y,meridian=mer))
assert local
# y is a 5-cycle, so each listed action is transitive. Thus the q=3
# local survivor is not wrongly excluded; it is the global assembly that fails.

# Exact peripheral identities in the ordered (m0,l0) lattice.
m=(1,0);ell=(0,1);d=(9,1);h=(17,2);h0=(10,1)
assert 9*2-17==1
assert tuple(2*d[i]-h[i] for i in range(2))==m
assert tuple(3*d[i]-h[i] for i in range(2))==h0
# Independent Smith-style test of the torsion obstruction for two 2-cones:
# presentation columns q1,q2,h with rows (2,0,1),(0,2,1).
minors=[4,2,-2]
assert gcd(gcd(abs(minors[0]),abs(minors[1])),abs(minors[2]))==2
print(json.dumps(dict(status='PASS',scope='necessary cover equations and independent local permutation control',
    cable_cases=cable,companion_rows=edge,global_assemblies=len(assemblies),
    local_q3_actions=len(local),local_q3_witness=local[0],
    peripheral_basis_determinant=1,two_cone_torsion=2),indent=2))
