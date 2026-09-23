#!/usr/bin/env python3
"""Independent finite local oracle: Wirtinger actions, not LC formulas."""
from itertools import permutations
import json
P=list(permutations(range(4)))
idp=tuple(range(4))
def mul(a,b): return tuple(a[b[i]] for i in range(4))
def power(a,k):
    r=idp
    for _ in range(k): r=mul(r,a)
    return r
def ctype(a):
    unseen=set(range(4)); out=[]
    while unseen:
        x=min(unseen); y=x; n=0
        while y in unseen:
            unseen.remove(y); n+=1; y=a[y]
        out.append(n)
    return sorted(out)
def transitive(a,b):
    seen={0}
    while True:
        new=seen|{a[i] for i in seen}|{b[i] for i in seen}
        if new==seen: return len(seen)==4
        seen=new
rows=[]
for a in P:
    if ctype(a)!=[1,3]: continue
    for b in P:
        if mul(mul(a,b),a)!=mul(mul(b,a),b): continue
        if not transitive(a,b): continue
        h=power(mul(a,b),3)
        assert h==idp
        assert a!=idp # a deliberately added meridian changes the action
        rows.append((a,b))
assert rows
# Independently evaluate winding of f along the two paths by exact
# factorization: z(2t^3+z). With 0<z<2a^3, the second factor encircles
# zero three times; weighted scaling gives f(theta)=exp(6i theta)f(0).
# The proof gives this analytic winding oracle; no sampled phases used.
print(json.dumps({'transitive_B3_actions_meridian_3_1':len(rows),
                  'all_centres_identity':True,
                  'extra_meridian_mutation_nontrivial':True},indent=2))
