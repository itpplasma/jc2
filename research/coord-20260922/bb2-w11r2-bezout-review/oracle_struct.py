"""Independent oracle (bb2 review) for the w11r2 structural list, (N) leaf + partner Q at mu=27.
Different code path from check_system.py:
 * torus gluing: enumerate ALL index-N sublattices of Z^2 (HNF) and read off the orders of
   h1=(2,3), h2=(3,2) (det -5), instead of the divisibility rule L4;
 * core lifts: a degree-n lift of the order-3 exceptional fibre has fibre degree n/gcd(n,3),
   so a lift with local base degree delta has n=o*delta and needs gcd(o*delta,3)=delta;
 * orbifold RH for the base (annulus + cone 3, chi=-2/3), genus g in {0,1} reported separately;
 * inner tori: R (t=o, degree o) or M(e) with e/gcd(e,4)=o (degree e, f=1)."""
from fractions import Fraction as Fr
from math import gcd
from itertools import product
MU = 27
def hnf(N):
    for a in range(1, N+1):
        if N % a: continue
        c = N // a
        for b in range(c): yield (a, b, c)      # rows (a,b),(0,c)
def order(v, L):
    a, b, c = L
    for k in range(1, a*c+1):
        x, y = k*v[0], k*v[1]
        if x % a == 0 and (y - (x//a)*b) % c == 0: return k
def glue(N):  # achievable (o1,o2) for a connected torus lift of degree N
    return {(order((2,3), L), order((3,2), L)) for L in hnf(N)}
def core_opts(o, B):  # multisets of local base degrees (1 or 3) summing to B, consistent with o
    out = []
    for k3 in range(B//3+1):
        m = B - 3*k3
        if m and gcd(o, 3) != 1: continue        # delta=1 lift needs n=o prime to 3
        if k3 and gcd(3*o, 3) != 3: continue
        out.append((m, k3))                     # m cones of order 3, k3 smooth
    return out
def rh_b(o, B, g):  # possible total boundary counts b
    res = set()
    for m, k3 in core_opts(o, B):
        b = 2 - 2*g - Fr(-2, 3)*B - m*Fr(2, 3)
        if b.denominator == 1 and b >= 1: res.add(int(b))
    return res
def inner(o, deg):
    kinds = [('R', o)] + [('M', e) for e in range(1, MU+1) if e//gcd(e, 4) == o]
    out = []
    def rec(i, left, cur):
        if left == 0: out.append(tuple(cur)); return
        for j in range(i, len(kinds)):
            if kinds[j][1] <= left: rec(j, left-kinds[j][1], cur+[kinds[j]])
    rec(0, deg, []); return out
print('T~ (N=9): (o1,o2)=(3,9) achievable:', (3, 9) in glue(9))
for g in (0, 1):
    # Q over P2: degree 27, o=9, B=3; outer lifts: T~ (base 1) + others with total base 2
    Q = []
    for inn in inner(9, 27):
        for rest in ([2], [1, 1]):
            if len(inn) + 1 + len(rest) in rh_b(9, 3, g): Q.append((inn, tuple(rest)))
    print(f'g={g} Q options:', Q)
    lst = set()
    for inn, rest in Q:
        d2 = sum(t for k, t in inn if k == 'R'); e2 = tuple(sorted(e for k, e in inn if k == 'M'))
        # P1 pieces glued to the outer tori of Q other than T~ (one piece per torus or one for both)
        tori = [9*r for r in rest]
        groupings = [[[0], [1]], [[0, 1]]] if len(rest) == 2 else [[[0]]]
        for grp in groupings:
            def rec(gi, acc, info):
                if gi == len(grp):
                    d1 = 6 + sum(t for k, t in acc if k == 'R')
                    e1 = tuple(sorted([3] + [e for k, e in acc if k == 'M']))
                    lst.add((d1, e1, d2, e2, tuple(info))); return
                idx = grp[gi]
                chs = [sorted({o1 for o1, o2 in glue(tori[i]) if o2 == 9}) for i in idx]
                for ch in product(*chs):
                    if len(set(ch)) != 1: continue
                    o = ch[0]; deg = sum(tori[i] for i in idx)
                    if deg % o: continue
                    B = deg // o
                    for inn1 in inner(o, deg):
                        if len(inn1) + len(idx) in rh_b(o, B, g):
                            rec(gi+1, acc+list(inn1), info+[(o, inn1)])
            rec(0, [], [])
    for s in sorted(lst):
        d1, e1, d2, e2, info = s
        print(f'  g={g} d1={d1} e1={e1} d2={d2} e2={e2} delta={d1+d2-MU} mu-check={d1+sum(e1)==MU and d2+sum(e2)==MU} pieces={info}')
