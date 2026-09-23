"""Companion oracle: all index<=10 subgroup classes of <x,y|x^2=y^5> (GAP LowIndex).
mu0=x y^-2, la0=x^2 mu0^-10. One edge orbit with h_C=mu0^17 la0^2 trivial, all other
peripheral orbits leaves (mu0 trivial). Fill leaves by mu0 lifts; require H1(Q)=Z."""
from oracle_lib import *
from collections import Counter
import ast
rels=[[('x',2),('y',-5)]]
MU=[('x',1),('y',-2)]
LA=[('x',2)]+[('y',2),('x',-1)]*10       # mu0^-1 = y^2 x^-1
HC=MU*17+LA*2
surv=Counter(); allrec=Counter()
for line in open('torus_actions.txt'):
    n,rest=line.split(' ',1); n=int(n)
    a,b=rest.strip().split('] [')
    px=[int(v)-1 for v in ast.literal_eval(a+']')]; py=[int(v)-1 for v in ast.literal_eval('['+b)]
    P={'x':px,'y':py}
    assert word_perm(rels[0],P)==list(range(n))
    mu=word_perm(MU,P); la=word_perm(LA,P); hc=word_perm(HC,P)
    assert compose(mu,la)==compose(la,mu)
    orbs=orbits([mu,la],n)
    R=None
    for e,Oe in enumerate(orbs):
        if any(hc[i]!=i for i in Oe): continue
        leaves=[O for f,O in enumerate(orbs) if f!=e]
        if any(mu[i]!=i for O in leaves for i in O): continue
        if R is None: R=RS(P,rels)
        fills=[R.trace(MU,O[0]) for O in leaves]
        rk,tors=invariants(R.rows+fills,len(R.var))
        rec=(len(Oe),n,len(leaves))
        allrec[(rec,rk,tuple(tors))]+=1
        if rk==1 and not tors: surv[rec]+=1
print("records passing H1(Q)=Z  (L,D,r):",sorted(surv.items()))
print("records failing:",sorted(k for k in allrec if not (k[1]==1 and not k[2])))
