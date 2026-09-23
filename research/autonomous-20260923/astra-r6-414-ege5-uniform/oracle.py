#!/usr/bin/env python3
"""Rational orbifold and full source-star oracle; no floating arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd
import json


def records(total):
    out = []
    for D in range(1, total + 1):
        for n in range(1, D + 1):
            if D % n:
                continue
            d = D // n
            for r in range(d):
                q = d - r
                for x, y in product((0, 1), repeat=2):
                    if 1-F(x,2)-F(6*y,7) != -F(5*d,14)+r:
                        continue
                    if r == 0 and D % 2 == 0:
                        continue
                    out.append((q,r,n,n*q,D,x,y))
    return out


def profiles(e, G, A):
    for k in range(G+1):
        for t in range(1,G//2+2):
            if A == 0:
                # Independent fibre-filling equation, no zero-order cone.
                if G+k == 2*(e-t+1):
                    yield k,t,0
            else:
                for v in (0,1):
                    if A%2 == 0 and v:
                        continue
                    if 2*(t-1)+v == G-k:
                        yield k,t,v


cells=[]
for j in range(1,22,2):
    ceiling={1:12,3:11,5:9,7:8}.get(j,7)
    for e in range(5,ceiling+1):
        if gcd(e,17-j)>2:
            cells.append((j,e))
assert len(cells)==11
results=[]
for j,e in cells:
    G=gcd(e,17-j); N=e//G; A=(17-j)//G
    rec=records(2*e)
    before=[]; determinant=[]; complete=[]
    pp=list(profiles(e,G,A))
    for k,t,v in pp:
        for rr in combinations_with_replacement(rec,t):
            if sum(z[3] for z in rr)!=N*(G+k):
                continue
            if sum(z[4] for z in rr)!=2*e:
                continue
            item={'cap':[k,t,v], 'companions':rr}
            before.append(item)
            if any(N*j%z[0] for z in rr):
                continue
            determinant.append(item)
            if any(z[3]%N for z in rr):
                continue
            complete.append(item)
    results.append({'j':j,'e':e,'G':G,'N':N,'A':A,'cap_profiles':pp,
                    'arithmetic_stars':before,'determinant_stars':determinant,
                    'full_lattice_stars':complete})
    assert not complete
# Positive hostile-companion control: full rational equation accepts 7/4.
assert any(z[:5]==(4,3,1,4,7) for z in records(8))
# Mutation: forgetting exact fibre order admits a known scalar star.
mutated=[x for x in results if x['determinant_stars']]
assert len(mutated)==1 and (mutated[0]['j'],mutated[0]['e'])==(5,8)
assert len(mutated[0]['determinant_stars'])==1
# Torus-lattice controls: quotient of Lambda=< (5,0),(0,1) >.
# At j=5 hC=(23,2) has actual order 5, not 2, despite 5|2*j.
assert 5//gcd(5,23)==5 and (2*5)%5==0 and 5%2!=0
# At N=1,j=5 the same determinant guard accepts q=5 and hC must
# lie in Lambda; Lambda=< (1,0),(0,5) > has hC-order 5, rejecting
# that arbitrary lattice too. Satisfying guards is necessary, not sufficient.
assert 5//gcd(5,2)==5
print(json.dumps({'record_format':['q','r','n','L','D','epsilon2','epsilon7'],
                  'cells':results,'controls':'PASS','verdict':'all 11 full necessary systems empty'},indent=2))
