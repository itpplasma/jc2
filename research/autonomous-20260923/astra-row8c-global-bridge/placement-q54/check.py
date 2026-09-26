#!/usr/bin/env python3
"""Exact independent replay of piece-local placement restrictions."""
import json
import math
from pathlib import Path

root=Path(__file__).resolve().parents[4]
witness=json.loads((root/'research/autonomous-20260923/row8c-two-level-transport-low/witness.json').read_text())
X,Y,T=(witness[k] for k in ('X','Y','t'))
n=len(X)
identity=list(range(n))

def then(p,q):
    return [q[p[i]] for i in range(n)]

def power(p,k):
    if k<0:
        inverse=[0]*n
        for i,j in enumerate(p): inverse[j]=i
        return power(inverse,-k)
    result=identity
    for _ in range(k): result=then(result,p)
    return result

def cycles(p,subset=None):
    remaining=set(range(n) if subset is None else subset)
    answer=[]
    while remaining:
        start=min(remaining)
        cycle=[]
        q=start
        while q not in cycle:
            assert q in remaining
            cycle.append(q)
            q=p[q]
        assert q==start
        remaining.difference_update(cycle)
        answer.append(cycle)
    return answer

def orbits(permutations):
    unseen=set(range(n))
    answer=[]
    while unseen:
        seed=min(unseen)
        reached={seed}
        frontier=[seed]
        while frontier:
            a=frontier.pop()
            for p in permutations:
                b=p[a]
                if b not in reached:
                    reached.add(b)
                    frontier.append(b)
        unseen.difference_update(reached)
        answer.append(reached)
    return answer

assert then(X,Y)==then(Y,X)
H2=then(power(X,2),power(Y,3))
H1=then(power(X,3),power(Y,2))
assert power(T,3)==H2
M=then(power(T,-1),then(X,Y))
assert M==witness['m']
assert sorted(map(len,cycles(M)))==[1]*18+[36]
assert sorted(map(len,cycles(H2)))==[9]*6
missing=[c for c in cycles(M) if len(c)==36][0]
sigma=then(power(M,4),power(H2,-1))
assert all(sigma[i]==i for i in missing)

peripheral=orbits([X,Y])
assert [len(o) for o in peripheral]==[9,18,27]

def lattice_order(a,b,c,vector):
    vx,vy=vector
    n0=c//math.gcd(c,vy)
    horizontal=n0*vx-b*(n0*vy//c)
    return n0*a//math.gcd(a,horizontal)

def cap_menu(o):
    # Necessity e=o*g, g=gcd(e,4) in {1,2,4}, gives a proved finite list.
    return [o*g for g in (1,2,4) if math.gcd(o*g,4)==g]

table=[]
for label,orbit,lattice in zip(('T','2','3'),peripheral,((9,3,1),(18,14,1),(9,1,3))):
    h1cycle={len(c) for c in cycles(H1,orbit)}
    h2cycle={len(c) for c in cycles(H2,orbit)}
    assert len(h1cycle)==len(h2cycle)==1
    o1=h1cycle.pop()
    o2=h2cycle.pop()
    assert o1==lattice_order(*lattice,(3,2))
    assert o2==lattice_order(*lattice,(2,3))==9
    table.append({'torus':label,'index':len(orbit),'h1_order':o1,'h2_order':o2,'adjacent_cap_menu':cap_menu(o1)})
assert [row['h1_order'] for row in table]==[3,18,27]
assert cap_menu(9)==[9,18,36]
assert 2 not in cap_menu(9)
assert all(2 not in row['adjacent_cap_menu'] for row in table)

print(json.dumps({'status':'PASS','Q_inner_menu':['R9','R9','M36'],
                  'Q_allowed_cap_indices':cap_menu(9),'outer_tori':table,
                  'complete_complementary_cover_constructed':False},sort_keys=True))
