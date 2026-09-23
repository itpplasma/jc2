# Opus reviewer: local structure of the 720 b=5/2 reps from the numerical braid oracle.
import itertools
from collections import Counter
from grp import C3, orbits, s, sup
from braid import braids, act
A,ws=braids(2.5)
reps=[T for T in itertools.product(C3,repeat=3) if orbits(T)==1 and all(act(T,w)==T for a,w in ws)]
print("reps",len(reps),"loop braids",[(round(a.real,3),w) for a,w in ws])
c=Counter()
for T in reps:
    u4=len(sup(T[0])|sup(T[1])); assert act(T,[(0,1)]*5)==T
    Ta=act(T,[(0,-1),(1,-1)]); assert act(Ta,[(0,1)]*3)==Ta; u2=len(sup(Ta[0])|sup(Ta[1]))
    Tn=act(T,[(0,-1)]); assert act(Tn,[(1,1)]*2)==Tn
    nd='disjoint' if not (sup(Tn[1])&sup(Tn[2])) else ('equal' if Tn[1]==Tn[2] else 'other')
    c[(u4,u2,nd)]+=1
print("(|supp| A4-cusp pair, |supp| A2-cusp pair, node pair):",dict(c))
