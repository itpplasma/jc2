# bb1: (N) leaf, partner (1,9): exclusion of a degree-27 partner piece Q~.
# Inputs (w10r3 + review-opus, IPWS): l-basis images F(mu~_V)=(2,-3), h_2=(3,2), deg(T~->T)=9,
# Lambda={y=3x mod 9}; side-2 (r,s)=(2,3); w9r3 (S): missing o=e/gcd(e,4), base deg gcd(e,4), cone 4/gcd(e,4).
from itertools import product
from math import gcd
def det(a,b): return a[0]*b[1]-a[1]*b[0]
muV=(2,-3); h2=(3,2); inLam=lambda v:(v[1]-3*v[0])%9==0
# (1) o_2 and the cone of V~_1 in the h~_2 fibration
o2=next(t for t in range(1,100) if inLam((t*h2[0],t*h2[1])))
H=(o2*h2[0],o2*h2[1]); cone=abs(det(muV,H))//9
print("o_2 =",o2,"; F(h~_2) =",H,"; cone of V~_1 =",cone, "(det/9 exact:",det(muV,H)%9==0,")")
# (2) inner-torus options with fibre degree 9 (side 2): retained t=9 (base 1, cone 1); missing e: o=e/gcd(e,4)
opts=[("retained",1,1)]+[("cap e=%d"%e,gcd(e,4),4//gcd(e,4)) for e in range(1,200) if e//gcd(e,4)==9 and e%gcd(e,4)==0]
print("inner options (name, base degree, cone):",opts)
# (3) Euler: base of Q~ (degree 27j) is planar with a+b=2j+2; outer degrees sum 3j incl. T~ (deg 1)
def parts(n,allowed,k):
    if k==0: return [()] if n==0 else []
    return [(p,)+r for p in allowed if p<=n for r in parts(n-p,allowed,k-1) if not r or p<=r[0]]
for j in (1,2):
    surv=[]
    for a in range(1,2*j+2):
        b=2*j+2-a
        for outer in parts(3*j-1,range(1,3*j+1),a-1):
            for inner in parts(3*j,[1,2,4],b):
                surv.append((a,b,(1,)+outer,inner))
    print("j=%d survivors of Euler+degree count:"%j,len(surv), surv if j==1 else surv[:6])
# (4) Path A: j=1 forces M' = D^2(13,2[,4]); Moser => (13,2); Heegaard: h~_2 = +-2 mu_V +-13 mu_X, mu_X integral in Lambda
sols=[(x,y) for x,y in product(range(-400,401),repeat=2) if inLam((x,y)) and abs(det((x,y),muV))==9 and abs(det((x,y),H))==18]
print("Path A: integral mu_X with |mu_X.mu_V|=1, |mu_X.h~_2|=2 in |x|,|y|<=400:",sols)
# Path B: solve h~_2 = alpha mu_V + beta mu_X over Q (no box), with |alpha|=2,|beta|=13
ok=[]
for al,be in product((2,-2),(13,-13)):
    num=(H[0]-al*muV[0],H[1]-al*muV[1])
    ok.append((al,be,num,num[0]%be==0 and num[1]%be==0))
print("Path B (13 | F(h~_2)-alpha F(mu_V)?):",ok)
