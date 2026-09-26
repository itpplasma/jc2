"""C_* oracle: transitive reps of pi1(C)=<z,mu,la|[mu,la], z^2=mu^17 la^2> on D=5+k sheets,
m1=z mu^-8 la^-1 = one 5-cycle + k fixed, h_C=z^2 trivial (Bridge B (3.1)-(3.2)).
Fill retained m1 lifts and lambda = m1^10 h_C^-1 on the missing orbit; compute H1."""
from oracle_lib import *
from itertools import permutations
from collections import Counter
import json
rels=[[('mu',1),('la',1),('mu',-1),('la',-1)], [('z',2),('la',-2),('mu',-17)]]
import os
A=int(os.environ.get("ALPHA","10")); S=int(os.environ.get("BETA","-1"))
M1=[('z',1),('mu',-8),('la',-1)]
res=Counter(); bad=[]
def involutions(n):
    # all p with p^2=id
    def rec(rem,p):
        if not rem: yield list(p); return
        a=rem[0]; rest=rem[1:]
        p[a]=a; yield from rec(rest,p)
        for b in rest:
            p[a]=b; p[b]=a; yield from rec([c for c in rest if c!=b],p); p[b]=b
        p[a]=a
    yield from rec(list(range(n)),list(range(n)))
for k in range(0,6):
    D=5+k; m1=[1,2,3,4,0]+list(range(5,D))
    for z in involutions(D):
        d=compose(inv(z),m1)          # m1 = z*d (right action)
        if len(orbits([z,d],D))!=1: continue
        P={'z':z,'mu':pw(d,2),'la':pw(d,-17)}
        assert word_perm(M1,P)==m1
        assert word_perm(rels[1],P)==list(range(D))
        R=RS(P,rels)
        fills=[R.trace(M1,j) for j in range(5,D)]
        # conjugate so the loop starts at sheet 0 of the missing orbit: trace from sheet 0
        fills.append(R.trace((M1 if A>0 else [(g,-e) for g,e in reversed(M1)])*abs(A)+[("z",2*S)],0))
        rk,tors=invariants(R.rows+fills,len(R.var))
        t=len(orbits([d],D)); outer=tuple(sorted(len(o) for o in orbits([d],D)))
        ok=(rk==t and not tors)
        res[(k,t,outer,ok)]+=1
for key,v in sorted(res.items()):
    if key[3]: print("SURVIVE k=%d t=%d outer=%s count=%d"%(key[0],key[1],key[2],v))
print("failing (k,t) classes:",sorted(set((a,b) for a,b,c,ok in res if not ok)))
print("total transitive reps:",sum(res.values()))
