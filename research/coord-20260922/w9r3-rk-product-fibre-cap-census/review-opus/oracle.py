# Independent reviewer oracle (different code path from check_inactive_cap.py).
# Part 1: 2delta of generic rational one-place (r,s) curves via resultant of divided differences.
# Part 2: census computing mu from the base-orbifold identity and E_fill directly (not the L0 formula),
#         inherited cones restricted to divisors of r or s, S3 test = <=2 exceptional, coprime, Pi|E|=1.
# Part 3: sign sensitivity (inactive cap contributing +1/A instead of -1/A).
import sympy as sp, itertools, math, random
from fractions import Fraction as F
t,u=sp.symbols('t u')
def two_delta(r,s,seed):
    random.seed(seed)
    x=t**r+sum(random.randint(-9,9)*t**k for k in range(1,r))
    y=t**s+sum(random.randint(-9,9)*t**k for k in range(1,s))
    dx=sp.cancel((x-x.subs(t,u))/(t-u)); dy=sp.cancel((y-y.subs(t,u))/(t-u))
    R=sp.Poly(sp.resultant(dx,dy,u),t)
    g=sp.gcd(R.as_expr(),sp.diff(R.as_expr(),t))
    # cusps: x'=y'=0 would give a diagonal root; check immersed
    cusp=sp.degree(sp.gcd(sp.Poly(sp.diff(x,t),t),sp.Poly(sp.diff(y,t),t)).as_expr(),t) if True else 0
    return R.degree(), sp.degree(g,t), cusp
for (r,s,seed) in [(2,5,1),(3,5,2),(2,7,3),(3,4,4)]:
    d,g,c=two_delta(r,s,seed)
    print(f"({r},{s}) ordered double-pt params={d} (expect (r-1)(s-1)={(r-1)*(s-1)}), repeated-root deg={g}, cusp deg={c}, a=rs-2delta={r*s-d} vs r+s-1={r+s-1}")
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def census(sign_inactive=-1, rmax=9, hmax=4, umax=3):
    surv=[]
    for r in range(2,rmax+1):
      for s in range(r+1,rmax+1):
        if math.gcd(r,s)!=1: continue
        A=r+s-1; L0=r+s
        cones=[d for d in set(divs(r)+divs(s)) if d>1]
        for hM in range(1,hmax+1):
          for es in itertools.combinations_with_replacement(divs(A),hM):
            for uC in range(1,umax+1):
              for tt in range(0,3):
                for Ai in itertools.combinations_with_replacement(cones,tt):
                  rhs=2+sum(es)-hM-tt+sum(F(1,a) for a in Ai)
                  mu=rhs*F(r*s,L0)
                  if mu.denominator!=1 or mu<sum(es): continue
                  E=F(int(mu),r*s)-sum(F(e,A) for e in es)+sign_inactive*F(uC,A)
                  exc=list(Ai)+[A//e for e in es if A//e>1]+[A]*uC
                  if len(exc)>2: continue
                  if len(exc)==2 and math.gcd(*exc)!=1: continue
                  P=math.prod(exc) if exc else 1
                  if abs(E)*P!=1: continue
                  surv.append((r,s,hM,es,uC,Ai,int(mu),E))
    return surv
S=census()
print("sign -1/A survivors:",len(S),"distinct (hM,e,uC,t):",sorted({(x[2],x[3],x[4],len(x[5])) for x in S}))
print("  mu==rs for all:",all(x[6]==x[0]*x[1] for x in S), " E==-1/A:",all(x[7]==F(-1,x[0]+x[1]-1) for x in S))
S2=census(+1)
print("sign +1/A (sensitivity) survivors:",len(S2),sorted({(x[2],x[3],x[4],len(x[5])) for x in S2})[:6])
# Part 4: framing of inactive core from the solid-torus complement (reviewer derivation):
# on dV basis (lam,m), lam.m=1, h=lam+eps*A*m; complement meridian mu'=p lam+q m with lam.mu'=+-1, h.mu'=+-1.
for A in range(3,20):
  for eps in (1,-1):
    sols=[(p,q) for p in range(-5,6) for q in (-1,1) if abs(q-eps*A*p)==1]
    assert all(p==0 for p,q in sols), (A,eps,sols)
print("framing: complement meridian = +-m for all A>=3, both signs -> Q_MM=0")
