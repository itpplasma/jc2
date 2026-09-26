# Integer filter: quasi-homogeneous Z_g-equivariant germs with u=0 restriction (c^{gp},c^{gq})
# have local degree g*d_s with d_s = g p q e/(g(p+q)-1). List (p,q) giving integer d_s.
from math import gcd
import sys
for (g,x) in [(2,1),(6,1),(13,2)]:
    e=g+x; out=[]
    for p in range(2,60):
        for q in range(p+1,400):
            if gcd(p,q)!=1: continue
            den=g*(p+q)-1; num=g*p*q*e
            if num%den==0:
                ds=num//den; out.append((p,q,ds,ds-e,(p-1)*(q-1)//2))
    print("g=%d |x|=%d e=%d: (p,q,d_s,c_s,delta) first:"%(g,x,e), out[:12])
