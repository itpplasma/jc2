# (O5) local-model residue: lattice of T=(S^1_u x S^1_c)/Z_g, generator (1/g,-w/g); the P_1 meridian beta=(0,1),
#      fibre m=(1,0); beta = g*sigma + nu*m with sigma the D_s-side section; d0=-sigma (opposite side).
#      Lemma S predicts nu*e = -1 (mod g) for the d0-side coefficient; check it forces w = e (mod g) (ADM B2 type).
# (O6) independent recount of the hM=2 arithmetic filter (different loop order), plus mu integrality and d>=0.
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
ok5=True
for g in range(2,30):
    for w in range(1,g):
        if gcd(g,w)!=1: continue
        i=next(i for i in range(g) if (-i*w-1)%g==0)   # (i/g, 1/g) in L
        nu_d0 = i % g                                   # beta = g*sigma - i*m = -(g*d0 + i*m) up to j*g
        for e in range(2,40):
            if gcd(e,g)!=1: continue
            pred = (nu_d0*e+1)%g==0                     # Lemma S: nu*e = -1 mod g
            ok5 &= (pred == ((w-e)%g==0))
print('O5 Lemma-S residue <=> B2 type w=e (mod g):', ok5)
keys=set(); keys_mu=set()
# enumerate by (t,cones,a1,a2) first is the author's order; here loop g,a1,a2 outer and derive L0, then cones
conesets=[()]+[(A,) for A in range(2,14)]+[c for c in cwr(range(2,14),2) if gcd(*c)==1]
for g in range(2,13):
  for a1 in range(1,41):
    for a2 in range(1,41):
      for cones in conesets:
        t=len(cones)
        if t+(a1>1)+(a2>1)>2: continue
        D=prod(cones); Pi=D*a1*a2
        L0=Pi*(t-sum(F(1,A) for A in cones)+F(1,a1)+F(1,a2))
        if L0.denominator!=1 or L0<5: continue
        L0=int(L0)
        if (g*L0-1)%a1 or (L0-1)%a2 or (1-g*D*a2)%a1 or (1-D*a1)%a2: continue
        e1=(g*L0-1)//a1; e2=(L0-1)//a2
        if not (2<=g<=e1-1): continue
        pairs=[(r,L0-r) for r in range(2,(L0+1)//2) if r<L0-r and gcd(r,L0-r)==1 and all(r%A==0 or (L0-r)%A==0 for A in cones)]
        if not pairs: continue
        keys.add((t,cones,a1,a2,g))
        for r,s in pairs:
            mu=F(r*s)*(e1+e2-t+sum(F(1,A) for A in cones))/L0
            if mu.denominator==1 and mu-e1-e2>=0: keys_mu.add((t,cones,a1,a2,g)); break
print('O6 hM=2 filter survivors:',len(keys),' with integral mu and d>=0:',len(keys_mu))
import sys; sys.exit(0 if ok5 else 1)
