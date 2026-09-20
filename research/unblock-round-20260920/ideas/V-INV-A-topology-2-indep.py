# Independent verifier for P-INV-A-topology-2 (written from the STATEMENTS, not
# from the packet's code).  (1) brute-force Lemma (GEN); (2) independent passport
# recount incl. the r>=2 restriction forced by LANG91-T19-IV.
import itertools, sys
from itertools import permutations, combinations_with_replacement as cwr

def kappa(p):                      # p : tuple, image of 0..n-1
    n=len(p); seen=[False]*n; c=0
    for i in range(n):
        if not seen[i]:
            c+=1; j=i
            while not seen[j]: seen[j]=True; j=p[j]
    return n-c

def transitive(gens,n):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in gens:
            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
    return len(seen)==n

print("== L1 exhaustive Lemma (GEN): ALL pairs and triples in S_n ==")
for n in (2,3,4):
    P=list(permutations(range(n))); bad=0; tot=0; eq=0
    for k in (1,2,3):
        for gens in itertools.product(P,repeat=k):
            if transitive(gens,n):
                tot+=1; s=sum(kappa(g) for g in gens)
                if s< n-1: bad+=1
                if s==n-1: eq+=1
    print(f"   n={n}: transitive gen-tuples(k<=3)={tot}  violations={bad}  equality={eq}")

print("== L2 exhaustive n=5, k<=2 ==")
n=5; P=list(permutations(range(n))); bad=0; tot=0
for k in (1,2):
    for gens in itertools.product(P,repeat=k):
        if transitive(gens,n):
            tot+=1
            if sum(kappa(g) for g in gens)<n-1: bad+=1
print(f"   n=5: transitive tuples={tot} violations={bad}")

print("== L3 the lemma is FALSE without transitivity (explicit witness) ==")
g=(1,0,2,3)   # a transposition in S_4
print(f"   n=4 gens=[(0 1)] sum kappa=1 < 3 ; transitive={transitive([g],4)}")

# ---------- passports ----------
MU,RMAX,KMAX,MPMAX=14,3,3,4
def comps(mmax):
    out=[]
    for mp in range(1,MPMAX+1):
        for m in range(1,mmax+1):
            for F in range(1,m+1):
                out.append((mp,m,F))
    return out
ALL=comps(MU-1)
tot=exc=0; r1m1=r1m1exc=0
by_r={r:[0,0] for r in range(1,RMAX+1)}
for k in range(1,KMAX+1):
    for cs in cwr(ALL,k):
        sm=sum(c[1] for c in cs)
        for mu in range(2,MU+1):
            if sm>mu-1: continue
            Theta=sum(c[0]*(c[1]-c[2]) for c in cs)
            for r in range(1,RMAX+1):
                tot+=1; by_r[r][0]+=1
                viol = r*Theta < mu-1
                if viol: exc+=1; by_r[r][1]+=1
                if r==1 and all(c[0]==1 for c in cs):
                    r1m1+=1
                    if viol: r1m1exc+=1
print("== R-INDEP passport recount (my own enumeration) ==")
print(f"   admissible reduced passports (mu<=14,k<=3,r<=3,m'<=4,E2): {tot}")
print(f"   excluded by r*Theta < mu-1                              : {exc}")
print(f"   Corollary A sector (r=1, all m'=1): {r1m1} of which excluded {r1m1exc}")
for r in range(1,RMAX+1):
    a,e=by_r[r]; print(f"   r={r}: admissible {a} excluded {e} ({100.0*e/a:.1f}%)")
a=sum(by_r[r][0] for r in (2,3)); e=sum(by_r[r][1] for r in (2,3))
print(f"   r>=2 only (LANG91-T19-IV: a reduced counterexample has r,s>=2):")
print(f"   admissible {a} excluded {e} ({100.0*e/a:.1f}%)")
