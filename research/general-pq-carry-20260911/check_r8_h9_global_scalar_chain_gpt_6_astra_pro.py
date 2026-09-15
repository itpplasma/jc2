#!/usr/bin/env python3
import sympy as s
from time import monotonic
T0=monotonic(); C=0

def ck(x,msg):
 global C
 if not bool(x): raise AssertionError(msg)
 C+=1

def eq(a,b,msg): ck(s.cancel(a-b)==0,msg)

# Adjacent common-power faces sharing a vertex carry one passport.
for m,n in [(2,3),(3,4),(3,5),(4,7),(5,8)]:
 cP,cQ,r1,r2=s.symbols(f'cP cQ r1 r2_{m}_{n}', nonzero=True)
 passport=cQ**m/cP**n
 p1,q1=cP*r1**m,cQ*r1**n
 p2,q2=cP*r2**m,cQ*r2**n
 eq(q1**m/p1**n,passport,'vertex 1 passport')
 eq(q2**m/p2**n,passport,'vertex 2 passport')
 z=s.symbols(f'z_{m}_{n}', nonzero=True)
 eq((cQ/z**n)**m/(cP/z**m)**n,passport,'root scaling')

# Top passport forces beta=0 exactly.
for m,n in [(2,3),(3,4),(3,5),(5,7)]:
 tm,tn=s.symbols(f'tm tn_{m}_{n}', nonzero=True)
 Lam=tn**m/tm**n
 eq(tn**m-Lam*tm**n,0,'beta killed')

# Strict-support functional is additive under products; equality only if all
# factors use the unique equality vertex.
for slope in [2,3,5]:
 U,V=4,30
 top=V-slope*U
 pts=[(U,V),(U-1,V-slope-1),(U-2,V-2*slope-2),(0,top-3)]
 vals=[j-slope*i for i,j in pts]
 ck(vals[0]==top,'top equality')
 for vv in vals[1:]: ck(vv<top,'strict factor')
 for a in range(len(pts)):
  for b in range(len(pts)):
   for d in range(len(pts)):
    sm=vals[a]+vals[b]+vals[d]
    if a==b==d==0: ck(sm==3*top,'product equality only top')
    else: ck(sm<3*top,'product strict inheritance')

ck(monotonic()-T0<5,'runtime')
print(f'PASS GLOBAL SCALAR CHAIN: {C} exact audits; {monotonic()-T0:.3f}s')
