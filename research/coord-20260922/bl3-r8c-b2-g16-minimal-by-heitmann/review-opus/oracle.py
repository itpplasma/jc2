"""Reviewer oracle (different code path from mn_family_check.py).
(1) v11 of every A0 in [ALG] v1 p.25 tables, transcribed by the reviewer.
(2) Prop 3.2 in its ORIGINAL rational form (3.17) AND (3.18) separately,
    with Fractions, k over 1<=k<l-a/b, divisibility k/e_k | n (resp. m),
    for every final corner of the table; report which families contain a pair
    with min(m,n)=2 and, for A0=(4,12), all pairs with max<=60.
(3) closed form: 3m-2n=1 <=> (m,n)=(2t+1,3t+1)."""
from fractions import Fraction as F
from math import gcd
A0 = {'F1':(4,12),'F2':(5,20),'F3':(5,20),'F4':(5,20),'F5':(5,20),'F6':(5,20),
 'F7':(6,15),'F8':(6,15),'F9':(7,21),'F10':(7,21),'F11':(7,21),'F12':(8,24),
 'F13':(9,21),'F14':(9,24),'F15':(9,24),'F16':(9,24),'F17':(9,24),
 'F18':(6,18),'F19':(6,18),'F20':(6,24),'F21':(6,24),'F22':(8,24),'F23':(8,24),'F24':(8,24)}
FIN = {'F1':(7,4,3),'F2':(7,5,2),'F3':(8,5,3),'F5':(9,5,4),'F7':(7,3,4),'F8':(8,3,5),
 'F9':(11,7,2),'F10':(13,7,3),'F12':(13,4,5),'F13':(13,3,7),'F16':(10,3,7),
 'F17':(11,3,8),'F22':(5,4,2),'F23':(11,4,4),'F24':(19,8,3)}
print("v11(A0)=16 families:", [f for f,(x,y) in A0.items() if x+y==16])
print("v11 set:", sorted({x+y for x,y in A0.values()}))
def pairs(a,l,b,N):
    out=set()
    k=1
    while F(k) < F(l)-F(a,b):
        e=gcd(k,b*l-a)
        for m in range(2,N):
            for n in range(2,N):
                if gcd(m,n)!=1: continue
                if n%(k//e)==0 and (m+n)*b - F(n*e,k)*F(b*l-a,e)==1: out.add((m,n))
                if m%(k//e)==0 and (m+n)*b - F(m*e,k)*F(b*l-a,e)==1: out.add((m,n))
        k+=1
    return out
S = pairs(7,4,3,61)
print("A1=(7|4,3) pairs max<=60:", sorted(S))
print("closed form 3m-2n=1 or 3n-2m=1:", S == {(m,n) for m in range(2,61) for n in range(2,61)
      if gcd(m,n)==1 and (3*m-2*n==1 or 3*n-2*m==1)})
print("min(m,n)=2 in F1 (incl. swap):", any(2 in p for p in S))
print("families with an (m,n) having min=2 (N<40):",
      [f for f,(a,l,b) in FIN.items() if any(2 in p for p in pairs(a,l,b,40))])
