# bb4 check of Lemma K (knot-exterior fibre-slope transfer) on an outer torus T~'_k of Q~.
# Coordinates of counter-model B (bb3 orbit-bound s.1): h1=(3,2), h2=(2,3); F_*H_1(T~'_k)=Lam of index N=9d,
# h~2 -> 9h2 (fibre degree 9), h~1 -> o h1 (o = order of h1 mod Lam). Intersection on T~: det(Fu,Fw)/N.
# PATH A (hand algebra, s.2 of proof.md): o=9d forced, mu solves 2a-3b=+-1, 3a-2b=+-13d; solvable iff d=2,3 mod 5.
# PATH B (this brute force, independent): enumerate all index-9d lattices (HNF), all mu in Lam (box) primitive in Lam
# with |mu.h~2|=13 and |mu.h~1| in {0,1}; for knotted Seifert-outer W: h~1 = +-(n mu + lam) (cable/torus, |n|>=2,
# mu.lam=+-1) or h~1=+-mu (composing). q=|lam.h~2| must be = +-6 mod 13 (J2 Step 4). Report survivors.
from math import gcd
h1=(3,2); h2=(2,3)
det=lambda u,w:u[0]*w[1]-u[1]*w[0]
def lattices(N):
    for a in range(1,N+1):
        if N%a: continue
        c=N//a
        for b in range(a): yield ((a,0),(b,c))   # Lam = Z(a,0)+Z(b,c), 0<=b<a (row HNF on (x,y))
def inlat(v,L):
    (a,_),(b,c)=L
    if v[1]%c: return False
    k=v[1]//c; return (v[0]-k*b)%a==0
def order(v,L):
    for k in range(1,200):
        if inlat((k*v[0],k*v[1]),L): return k
res=[]
for d in (1,2,3,4):
    N=9*d
    for L in lattices(N):
        if order(h2,L)!=9: continue
        o=order(h1,L)
        H1=(o*h1[0],o*h1[1]); H2=(9*h2[0],9*h2[1])
        I=lambda u,w: det(u,w)//N if det(u,w)%N==0 else None
        cands=[]
        B=6*N
        for x in range(-B,B+1):
            for y in range(-B,B+1):
                v=(x,y)
                if not inlat(v,L) or v==(0,0): continue
                if abs(I(v,H2))!=13 or abs(I(v,H1))>1: continue
                # primitive in Lam: v/k not in Lam for k>1
                if any(x%k==0 and y%k==0 and inlat((x//k,y//k),L) for k in range(2,40)): continue
                cands.append(v)
        for v in cands:
            ok=[]
            if abs(I(v,H1))==0:   # composing space: h~1 = +-mu, needs |mu.h~2| = |h~1.h~2|
                if abs(I(H1,H2))==13: ok.append(("composing",None))
            else:
                for s in (1,-1):
                    for n in range(-60,61):
                        if abs(n)<2: continue
                        lam=(s*H1[0]-n*v[0], s*H1[1]-n*v[1])
                        if abs(I(v,lam))!=1: continue
                        q=abs(I(lam,H2))
                        if q%13 in (6,7): ok.append((n,q))
            if ok: res.append((d,L,o,v,ok[:3]))
    print("d=%d done"%d, flush=True)
surv=sorted({(d,L,o,v if v[0]>0 else (-v[0],-v[1])) for d,L,o,v,_ in res})
print("survivors (d, Lam HNF, o, F mu):")
for s in surv: print(" ",s)
for d,L,o,v,ok in res[:6]: print("  sample",d,o,v,"(pq,q):",ok)
# coverage: number of admissible lattices per d (must match bb3 lattices.log: 9 each)
for d in (1,2,3,4):
    Ls=[L for L in lattices(9*d) if order(h2,L)==9]
    print("d=%d admissible lattices (h2 order 9): %d, o-values %s"%(d,len(Ls),sorted(order(h1,L) for L in Ls)))
