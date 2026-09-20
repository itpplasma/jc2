#!/usr/bin/env python3
"""Exhaust every subgroup of C2 wr S3 in its literal six-point action.
Author computation; not a classification of polynomial Keller maps.
"""
from itertools import permutations, product
from collections import deque, Counter
import json

def main():
    perms=[]
    for sigma in permutations(range(3)):
        for v in product(range(2),repeat=3):
            perms.append(tuple(2*sigma[i]+(j^v[i]) for i in range(3) for j in range(2)))
    perms=sorted(set(perms)); assert len(perms)==48
    ix={p:i for i,p in enumerate(perms)}
    identity=ix[tuple(range(6))]
    mult=[[ix[tuple(p[q[i]] for i in range(6))] for q in perms] for p in perms]
    def closure(gens):
        gens=tuple(gens); seen={identity}; todo=[identity]
        while todo:
            p=todo.pop()
            for g in gens:
                q=mult[p][g]
                if q not in seen: seen.add(q); todo.append(q)
        return frozenset(seen)
    start=frozenset([identity]); subgroups={start}; todo=deque([start])
    # Exhaustive induction on added generators, no subgroup classification imported.
    while todo:
        H=todo.popleft()
        for g in range(48):
            if g not in H:
                K=closure(tuple(H)+(g,))
                if K not in subgroups: subgroups.add(K); todo.append(K)
    rows=[]
    for H in sorted(subgroups,key=lambda x:(len(x),tuple(sorted(x)))):
        blocks={tuple(perms[g][2*i]//2 for i in range(3)) for g in H}
        if len(blocks)!=6 or len({perms[g][0] for g in H})!=6: continue
        ker=[g for g in H if all(perms[g][2*i]//2==i for i in range(3))]
        fixed=[g for g in H if any(perms[g][2*i]==2*i and perms[g][2*i+1]==2*i+1 for i in range(3))]
        # This set is conjugation invariant in the wreath product: its generated
        # subgroup is already its normal closure in H.
        N=closure(fixed)
        assert N<=H
        for a in H:
            ainv=next(b for b in H if mult[a][b]==identity)
            assert all(mult[mult[a][g]][ainv] in N for g in N)
        rows.append({'order':len(H),'kernel_order':len(ker),
                     'fixed_block_generated_order':len(N),'passes_normal_generation':N==H,
                     'permutations':[list(perms[g]) for g in sorted(H)]})
    surviving=[r for r in rows if r['passes_normal_generation']]
    assert {r['order'] for r in surviving}=={24,48}
    assert any(r['kernel_order']==1 for r in rows) # mutation: [L:K]=2 does not imply V!=0
    assert all(not r['passes_normal_generation'] for r in rows if r['kernel_order'] in (1,2))
    return {'status':'PASS','scope':'all literal wreath subgroups; no source-realizability claim',
            'total_subgroups':len(subgroups),'transitive_with_S3_quotient':len(rows),
            'survivor_order_counts':dict(Counter(r['order'] for r in surviving)),
            'rows':rows,'independent_review':'pending'}
if __name__=='__main__': print(json.dumps(main(),indent=2))
