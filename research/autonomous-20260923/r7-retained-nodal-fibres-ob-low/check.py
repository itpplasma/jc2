#!/usr/bin/env python3
"""Independent local-link permutation oracle; not a full-geometry enumeration."""
from itertools import permutations
import json

def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inverse(a): return tuple(a.index(i) for i in range(len(a)))
def commute(a,b): return compose(a,b)==compose(b,a)
def support(a): return {i for i,v in enumerate(a) if i!=v}
S=list(permutations(range(4)))
ident=tuple(range(4))
counts={'S4_assignments':0,'triple_link_assignments':0,'OB_commutator_assignments':0,
        'equal_disjoint_pairs':0}
for a in S:
    for b in S:
        if a==b and not support(a)&support(b):
            counts['equal_disjoint_pairs']+=1
            assert a==ident
        for ell in S:
            counts['S4_assignments']+=1
            z=compose(compose(a,b),ell)
            triple=all(commute(z,g) for g in (a,b,ell))
            counts['triple_link_assignments']+=triple
            lhs=triple and commute(a,b)
            rhs=commute(a,b) and commute(a,ell) and commute(b,ell)
            assert lhs==rhs
            counts['OB_commutator_assignments']+=lhs
# Ordinary triple control: product central is weaker than OB.
a=(1,0,2); b=(0,2,1); ell=inverse(compose(a,b))
z=compose(compose(a,b),ell)
assert all(commute(z,g) for g in (a,b,ell)) and not commute(a,b)
# Full RNF1 action: trivial fibre, two noncommuting line lassos.
assert not commute(a,b)
assert all(commute(tuple(range(3)),t) for t in (a,b))
counts['three_line_control_detected']=True
counts['two_line_free_factor_nonabelian_action']=True
print(json.dumps(counts,indent=2))
