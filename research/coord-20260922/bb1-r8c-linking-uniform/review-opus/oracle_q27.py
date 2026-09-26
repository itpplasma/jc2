# Reviewer oracle for Q27 (different code path from check_q27.py).
# Works in INTRINSIC coordinates of H_1(T~) (a Z-basis of Lambda), via Smith/HNF and Seifert invariants,
# not via boxes of F-images.  Inputs (IPWS, review-opus): F(mu_V)=(2,-3), h_2=(3,2), Lambda={y=3x mod 9}.
from itertools import combinations_with_replacement as cwr
from fractions import Fraction
from math import gcd
def det(a,b): return a[0]*b[1]-a[1]*b[0]
# (A) Lambda: check index, membership, and o_1, o_2 as orders in Z^2/Lambda (brute force on the finite group)
inL=lambda v:(v[1]-3*v[0])%9==0
cos={(x%9,(y-3*x)%9) for x in range(9) for y in range(9)}  # Z^2/Lambda ~ via (x mod ?, y-3x mod 9)
idx=len({ (y-3*x)%9 for x in range(-20,21) for y in range(-20,21)})
print("(A) index of Lambda =",idx,"; (2,-3),(6,9),(27,18) in Lambda:",[inL(v) for v in [(2,-3),(6,9),(27,18)]])
order=lambda v:next(t for t in range(1,100) if inL((t*v[0],t*v[1])))
print("    ord h_1=(2,3):",order((2,3)),"; ord h_2=(3,2):",order((3,2)))
# (B) intrinsic basis of Lambda containing mu_V: e1=(2,-3), find e2 with det(e1,e2)=9 (so {e1,e2} is a Z-basis)
e1=(2,-3); e2=next((x,y) for x in range(-9,10) for y in range(-30,31) if inL((x,y)) and det(e1,(x,y))==9)
H=(27,18)  # F(h~_2)=9 h_2 (primitive in Lambda?)
# coordinates of H in basis (e1,e2): solve H=a e1+b e2 exactly
a=Fraction(det(H,e2),det(e1,e2)); b=Fraction(det(e1,H),det(e1,e2))
print("(B) e2 =",e2,"; h~_2 = %s*mu_V + %s*e2"%(a,b),"; primitive:",gcd(int(a),int(b))==1)
alpha=abs(int(b)); A=int(a)%alpha
print("    |mu_V.h~_2| = alpha =",alpha,"; h~_2 = %d mu_V mod %d H_1(T~)"%(A,alpha))
# Seifert invariant beta of V~_1 in the h~_2 fibration: mu_V = alpha Q + beta h (Q.h=1) <=> A*beta = 1 mod alpha
beta=next(t for t in range(alpha) if (A*t)%alpha==1)
print("    Seifert invariant (alpha,beta) of V~_1 =",(alpha,beta),"(beta up to sign)")
# (C) S3 = V(13,b1) u V(q,b2) along matching fibres iff |q*b1 + 13*b2| = 1 for some b2: i.e. q*beta = +-1 mod 13
ok=[q for q in range(1,40) if gcd(q,alpha)==1 and ((q*beta)%alpha in (1,alpha-1))]
print("(C) core orders q of X~=S3-V~_1 compatible with a Heegaard torus (q<40):",ok)
# (D) minimal |H_1(V~_1 u X~)| when X~ is a fibred solid torus of core order q: min |mu_V.mu_X| over mu_X=(p,s) (basis e1,e2)
# with |mu_X.h~_2|=q ; intersection in basis (e1,e2): det in coefficients.
def minH1(q):
    best=None
    for p in range(-60,61):
        for s in range(-60,61):
            if gcd(p,s)!=1: continue
            if abs(p*int(b)-s*int(a))==q:
                v=abs(s)  # mu_V=(1,0): det((1,0),(p,s))=s
                best=v if best is None else min(best,v)
    return best
print("(D) min |H_1| for X~ core order q: q=1:",minH1(1)," q=2:",minH1(2)," q=4:",minH1(4)," q=6:",minH1(6)," q=7:",minH1(7))
# (E) degree patterns from Riemann-Hurwitz, generated independently (multisets), j=1,2
menu={"R9":(1,1),"M9":(1,4),"M18":(2,2),"M36":(4,1)}  # name:(base degree, cone)
for j in (1,2):
    D=3*j; chi=D*Fraction(-2,3); holes=2-chi  # genus 0 (subset of S3), no cones
    sols=[]
    for nin in range(1,int(holes)):
        nout=int(holes)-nin
        for inner in cwr(sorted(menu),nin):
            if sum(menu[x][0] for x in inner)!=D: continue
            for outer in cwr(range(1,D+1),nout-1):
                if 1+sum(outer)==D: sols.append((("T~",)+outer,inner))
    print("(E) j=%d: base chi=%s, holes=%s, patterns=%d"%(j,chi,holes,len(sols)))
    if j==1: print("    ",sols)
# (F) cycle lemma: x-cycle of length L gives x^3 cycles of length L/gcd(L,3); require 9
print("(F) L with L/gcd(L,3)=9, L<=200:",[L for L in range(1,201) if L//gcd(L,3)==9 and L%gcd(L,3)==0])
# (G) cap cones from chart: Lambda_j=<(1,k),(0,e)> in (l,m_K), h=(-1,0); cone = |det(lambda, h~)| with lambda=nu-b m
for e in (9,18,36):
  for bb in (-2,0,3):
    k=e*bb+4; o=next(t for t in range(1,99) if (t*k)%e==0)
    ht=(-o, o*k//e)  # coordinates in (nu,m): t*(-l) = -t*nu + (t k/e) m
    print("(G) e=%d b=%d: o=%d eps=%d cone=%d"%(e,bb,o,e//o,abs(det((1,-bb),ht))),end="; ")
  print()
# (E') collapse R9/M9 (both base degree 1) to compare with the author's degree-tuple count
for j in (1,2):
    D=3*j; holes=2+2*j; pats=set()
    for nin in range(1,holes):
        for inner in cwr((1,2,4),nin):
            if sum(inner)!=D: continue
            for outer in cwr(range(1,D+1),holes-nin-1):
                if 1+sum(outer)==D: pats.add((outer,inner))
    print("(E') j=%d degree-tuple patterns:"%j,len(pats))
