# Necessary monomial condition for a quasi-homogeneous germ with Jac = kappa*u^(e-1):
# one of P,Q contains an invariant pure power u^a, the other an invariant u^a' c
# (weights wt(u)=g(p+q)-1, wt(c)=e; P weight g p e, Q weight g q e).
from math import gcd
import sys
def has(g,x,e,Wu,tot,b):
    a,rem=divmod(tot-b*e,Wu)
    return rem==0 and a>=1 and (a-x*b)%g==0
for (g,x) in [(2,1),(6,1),(13,2),(3,2),(5,2),(7,2)]:
    e=g+x; out=[]
    for p in range(2,40):
        for q in range(p+1,400):
            if gcd(p,q)!=1: continue
            Wu=g*(p+q)-1
            if (g*p*q*e)%Wu: continue
            TP,TQ=g*p*e,g*q*e
            ok=(has(g,x,e,Wu,TP,0) and has(g,x,e,Wu,TQ,1)) or (has(g,x,e,Wu,TP,1) and has(g,x,e,Wu,TQ,0))
            if ok: out.append((p,q,g*p*q*e//Wu - e))
    print("g=%d |x|=%d e=%d: (p,q,c_s) passing:"%(g,x,e), out[:10])
