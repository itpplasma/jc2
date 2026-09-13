"""Enumerate residual source tuples surviving the repo's PROVED restrictions and
map them to ordinary degrees for literature calibration.

Proved restrictions used (PLAN.md 13 Sep 2026):
  0<alpha<beta coprime, Delta=beta-alpha>=2 (left-face theorem excludes Delta=1)
  q>p>=2, p does not divide q, d=gcd(p,q)
  active gcd g | p with 1<=g<d (g=d excluded via Makar-Limanov two-char-pairs)
  g*Delta>=2 (automatic when Delta>=2)
  g*Delta=2 => g=1, alpha=1, beta=3 (cubic model)
  g=2, Delta=2 => (alpha,beta) in {(1,3),(3,5)}
Ordinary degrees: N=(alpha+beta)p, M=(alpha+beta)q, gcd(N,M)=(alpha+beta)d.
Literature constants are placeholders until verified:
  Heitmann 1990: gcd(N,M)>=16 ; GGV 2017: gcd(N,M) != 2*prime ; Moh 1983: max(N,M)>100.
"""
from math import gcd
from sympy import isprime

def ok_tuple(alpha,beta,p,q,g):
    if not (0<alpha<beta and gcd(alpha,beta)==1): return False
    D=beta-alpha
    if D<2: return False
    if not (q>p>=2) or q%p==0: return False
    d=gcd(p,q)
    if not (p%g==0 and 1<=g<d): return False
    if g*D==2 and not (g==1 and alpha==1 and beta==3): return False
    if g==2 and D==2 and (alpha,beta) not in {(1,3),(3,5)}: return False
    return True

def lit_flags(N,M):
    G=gcd(N,M)
    f=[]
    if G<16: f.append("Heitmann gcd<16")
    if G%2==0 and isprime(G//2): f.append("GGV gcd=2*prime")
    if max(N,M)<=100: f.append("Moh max<=100")
    return f

rows=[]
for alpha in range(1,8):
    for beta in range(alpha+2,alpha+9):
        if gcd(alpha,beta)!=1: continue
        for p in range(2,40):
            for q in range(p+1,80):
                if q%p==0: continue
                d=gcd(p,q)
                if d<2: continue
                for g in range(1,d):
                    if p%g: continue
                    if ok_tuple(alpha,beta,p,q,g):
                        N=(alpha+beta)*p; M=(alpha+beta)*q
                        rows.append((max(N,M),alpha,beta,p,q,d,g,(beta-alpha)*g,N,M,gcd(N,M),lit_flags(N,M)))
rows.sort()
print("smallest 40 admissible tuples by max ordinary degree:")
print("maxdeg alpha beta  p  q  d  g gDelta   N   M gcd  literature-flags")
for r in rows[:40]:
    print(f"{r[0]:5d} {r[1]:5d} {r[2]:4d} {r[3]:3d} {r[4]:3d} {r[5]:2d} {r[6]:2d} {r[7]:5d} {r[8]:4d} {r[9]:4d} {r[10]:3d}  {'; '.join(r[11]) or 'survives all three'}")
print()
surv=[r for r in rows if not r[11]]
print("smallest admissible tuples surviving Heitmann+GGV+Moh placeholders:")
for r in surv[:25]:
    print(f"  maxdeg={r[0]} (alpha,beta)=({r[1]},{r[2]}) (p,q)=({r[3]},{r[4]}) d={r[5]} g={r[6]} gDelta={r[7]} (N,M)=({r[8]},{r[9]}) gcd={r[10]}")
print()
for (N,M) in [(72,108),(75,125)]:
    print(f"decompositions of ({N},{M}):")
    for r in rows:
        if (r[8],r[9])==(N,M): print("  ",r[1:11])
