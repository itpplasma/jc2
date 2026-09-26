#!/usr/bin/env python3
"""First-transition data of each d=24 chain (G44 original-frame s.1 arithmetic, NOT the clause check):
direction (rho,sigma) with v(A0)=v(A1); den = printed l of A1 (x-denominator); for a LENGTH-1 chain the
G44 rule 'A0' = A0 - s*(step), (1,-1)-value>0, A0'>=0' (s in (1/2)Z to be conservative)."""
from fractions import Fraction as Fr
from math import gcd
cells=[(42,(12,30),[(Fr(16,3),10),(Fr(11,6),3)]),(45,(12,33),[(Fr(11,3),8)]),(44,(11,33),[(Fr(19,4),8)]),
       (48,(12,36),[(12,33),(Fr(11,3),8)]),(48,(12,36),[(9,24),(Fr(11,3),8)]),
       (48,(12,36),[(Fr(21,4),9),(Fr(19,4),8)]),(48,(12,36),[(Fr(21,4),9),(Fr(12,4),5)]),
       (48,(12,36),[(12,30),(Fr(16,3),10),(Fr(11,6),3)])]
for G,A0,ch in cells:
    A1=ch[0]; dx=Fr(A0[0])-Fr(A1[0]); dy=Fr(A0[1])-Fr(A1[1])
    # rho*dx + sigma*dy = 0
    if dx==0: rs=(1,0)
    else:
        r,s=dy,-dx; L=1
        for q in (r,s): L=L*q.denominator//gcd(L,q.denominator)
        r,s=int(r*L),int(s*L); g=gcd(r,s); rs=(r//g,s//g)
        if rs[0]<0: rs=(-rs[0],-rs[1])
    mA1=(2*Fr(A1[0]),2*Fr(A1[1])); l1=Fr(A1[0]).denominator
    line=f"G={G} A0={A0} A1={tuple(str(x) for x in A1)} len={len(ch)} dir={rs} 2*A1 integral={l1==1} den(A1_x)={l1}"
    if len(ch)==1 and rs[1]==-1:
        rho=rs[0]; ks=[Fr(k,2) for k in range(0,200) if A0[1]-rho*Fr(k,2)>=0 and (A0[0]-Fr(k,2))-(A0[1]-rho*Fr(k,2))>0]
        line+=f"  A0' candidates={[(str(A0[0]-k),str(A0[1]-rho*k)) for k in ks]}"
    print(line)
