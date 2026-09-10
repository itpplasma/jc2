"""Mixed volumes for the two-line sector, normalised so MV(A,A)=2*Area(A).

  R_p = [0,alpha p] x [0,beta p]                      (rectangle theorem)
  T_p = conv{(0,0),(alpha p -1,0),(alpha p, beta p),(0, beta p -1)}
        (rectangle theorem + aligned leading rows + a generic constant term)

Bernstein/BKK gives  mu <= MV(N(P-a),N(Q-b)) <= MV(T_p,T_q) <= MV(R_p,R_q).
Prints MV(R_p,R_q) (checked against 2 alpha beta p q) and MV(T_p,T_q), and
fits the latter.
"""
from fractions import Fraction
import itertools, json, sys

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2: return pts
    def half(ps):
        st = []
        for p in ps:
            while len(st) >= 2 and (st[-1][0]-st[-2][0])*(p[1]-st[-2][1]) - (st[-1][1]-st[-2][1])*(p[0]-st[-2][0]) <= 0:
                st.pop()
            st.append(p)
        return st
    lo = half(pts); up = half(pts[::-1])
    return lo[:-1] + up[:-1]

def area2(poly):            # twice the area
    s = 0
    n = len(poly)
    for i in range(n):
        x1,y1 = poly[i]; x2,y2 = poly[(i+1)%n]
        s += x1*y2 - x2*y1
    return abs(s)

def minkowski(P, Q):
    return hull([(a+c, b+d) for (a,b) in P for (c,d) in Q])

def MV(P, Q):               # normalised: MV(A,A) = 2*Area(A) = area2(A)... check
    return Fraction(area2(minkowski(P,Q)) - area2(P) - area2(Q), 2)

def rect(a,b): return [(0,0),(a,0),(a,b),(0,b)]
def tee(a,b):  return hull([(0,0),(a-1,0),(a,b),(0,b-1)])

rows = []
ok = True
for alpha in range(1,5):
    for beta in range(alpha+1,7):
        from math import gcd
        if gcd(alpha,beta)!=1: continue
        for p in range(1,5):
            for q in range(1,7):
                if p==q: continue
                if q % p == 0 or p % q == 0: continue     # nondividing
                Rp, Rq = rect(alpha*p,beta*p), rect(alpha*q,beta*q)
                mvR = MV(Rp,Rq)
                if mvR != 2*alpha*beta*p*q: ok = False
                Tp, Tq = tee(alpha*p,beta*p), tee(alpha*q,beta*q)
                mvT = MV(Tp,Tq)
                rows.append(dict(alpha=alpha,beta=beta,p=p,q=q,
                                 MV_rect=int(mvR), MV_T=int(mvT),
                                 gap=int(mvR-mvT)))
print("MV(R_p,R_q) == 2*alpha*beta*p*q on all sampled parameters:", ok)
# try to fit the gap
import re
bad=[]
for r in rows:
    a,b,p,q = r['alpha'],r['beta'],r['p'],r['q']
    guess = (a+b)*min(p,q)                     # candidate
    if r['gap'] != guess: bad.append((r,guess))
print("candidate gap formula (alpha+beta)*min(p,q) fits:", not bad, "misses:", len(bad))
for r,g in bad[:6]: print("   ", r, "guess", g)
print(json.dumps(rows[:12], indent=1))
print("rows:", len(rows))
sys.exit(0 if ok else 1)
