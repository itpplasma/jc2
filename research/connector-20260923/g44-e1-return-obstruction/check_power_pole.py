#!/usr/bin/env python3
"""Exact finite-support diagnostics for power-pole-filter.md; not a proof review."""
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path


def crossing_edges(support, s):
    breaks=set()
    for (i,j),(a,b) in combinations(support,2):
        if j == b:
            continue
        r=Fraction(i-a,j-b)
        if s < r <= s+1:
            val=max(Fraction(x)-r*y for x,y in support)
            active=[v for v in support if v[0]-r*v[1]==val]
            if len(active)>1:
                breaks.add(r)
    ans=[]
    for r in sorted(breaks):
        val=max(Fraction(x)-r*y for x,y in support)
        active=sorted((v for v in support if v[0]-r*v[1]==val),key=lambda v:v[1])
        ans.append((r,val,active[0],active[-1]))
    return ans


def main():
    trials=admitted=positive=0
    for s,D,M in [(1,2,2),(2,2,2),(1,3,3),(2,3,3)]:
        T=((s+1)*D,D)
        pool=[(i,j) for j in range(D+1) for i in range(-1,(s+1)*D+1)
              if i-s*j<D]
        for n in range(1,4):
            for subset in combinations(pool,n):
                support=(T,)+subset
                trials+=1
                edges=crossing_edges(support,s)
                if any(value>0 and any(v%M for v in e0+e1) for _,value,e0,e1 in edges):
                    continue
                admitted+=1
                p=max(i-(s+1)*j for i,j in support)
                if p>0:
                    positive+=1
                    assert p%M == 0, (s,D,M,support,edges,p)
    # Explicit positive powers and failed-power controls, including G44 sizes.
    controls=0
    for M in range(2,12):
        # Convex endpoints of (X^6Y^2+X)^M; all intermediate monomials retained.
        support=tuple((6*k+M-k,2*k) for k in range(M+1))
        edges=crossing_edges(support,2)
        assert edges==[(Fraction(5,2),Fraction(M), (M,0),(6*M,2*M))]
        assert max(i-3*j for i,j in support)==M
        controls+=1
    for D,p in [(2,1),(3,2),(22,2),(33,3)]:
        support=((3*D,D),(p,0))
        edges=crossing_edges(support,2)
        assert max(i-3*j for i,j in support)==p
        assert any(any(v%D for v in e0+e1) for _,val,e0,e1 in edges if val>0)
        controls+=1
    print(json.dumps({'status':'PASS; exact finite-support diagnostics only',
                      'support_trials':trials,'hypothesis_admitted':admitted,
                      'positive_terminal_poles':positive,'controls':controls,
                      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))

if __name__=='__main__':
    main()
