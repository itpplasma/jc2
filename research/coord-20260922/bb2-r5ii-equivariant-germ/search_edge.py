# Search quasi-homogeneous Z_g-equivariant germs phi=(P,Q), weights wt(u)=W, wt(c)=1,
# with P(0,c)=c^{gp}, Q(0,c)=s*c^{gq}, Jac(P,Q)=kappa*u^{e-1}. P fixed from a small family;
# Q solved linearly from D Q = u^{e-1}, D = Jac(P,.). Exact rational arithmetic (sympy).
import sys, itertools
from fractions import Fraction
import sympy as sp
u,c=sp.symbols('u c')
def run(g,x,p,q,maxterms=2):
    e=g+x; W=sp.Rational(g*(p+q)-1,e)
    assert W.q==1; W=int(W)
    inv=lambda a,b:(a-x*b)%g==0
    def mons(wt): return [(a,wt-W*a) for a in range(wt//W+1) if inv(a,wt-W*a)]
    MP=mons(g*p); MQ=mons(g*q)
    extra=[m for m in MP if m[0]>0]
    found=[]
    for k in range(1,maxterms+1):
      for S in itertools.combinations(extra,k):
        for coefs in itertools.product([1,-1,2],repeat=k):
          P=c**(g*p)+sum(cf*u**a*c**b for cf,(a,b) in zip(coefs,S))
          bs=sp.symbols('b0:%d'%len(MQ))
          Q=sum(bi*u**a*c**b for bi,(a,b) in zip(bs,MQ))
          J=sp.expand(sp.diff(P,u)*sp.diff(Q,c)-sp.diff(P,c)*sp.diff(Q,u)-u**(e-1))
          eqs=sp.Poly(J,u,c).coeffs()
          sol=sp.solve(eqs,bs,dict=True)
          if not sol: continue
          Qs=Q.subs(sol[0]).subs({b:0 for b in bs})
          r0=sp.expand(Qs.subs(u,0))
          if r0==0: continue
          # finiteness: common zeros on c=1 and on u=1 slices
          fin1=sp.gcd(sp.Poly(P.subs(c,1),u),sp.Poly(Qs.subs(c,1),u)).degree()==0
          fin2=sp.gcd(sp.Poly(P.subs(u,1),c),sp.Poly(Qs.subs(u,1),c)).degree()==0
          if fin1 and fin2:
            found.append((P,sp.factor(Qs)))
            return found
    return found
g,x,p,q=map(int,sys.argv[1:5])
res=run(g,x,p,q)
print("g=%d x=%d (p,q)=(%d,%d):"%(g,x,p,q), "FOUND" if res else "none")
for P,Q in res: print("P =",P); print("Q =",Q)
