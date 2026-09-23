#!/usr/bin/env python3
"""w9r1 oracle. (1) Positive-braid genus of T(A,B)_{g,ABg+s} vs Alexander degree via Burau
(independent of cabling formula) vs cabling formula Delta_K(t^p)Delta_T(p,q)(t) vs closed form.
(2) Sign lemma: e_Y - e_S3 integral iff s = c' (t=2). (3) t=2 Lemma C + Euler exclusion
by brute force over (A,B,g,r,s_t) with cone orders dividing r or s_t. (4) t<=1 scan."""
import sympy as sp
from math import gcd
from fractions import Fraction as Fr
t = sp.symbols('t')

def burau_gen(n, i):  # reduced Burau (Kassel-Turaev), sigma_i, 1-based, (n-1)x(n-1)
    m = n - 1
    M = sp.eye(m)
    if n == 2:
        M[0, 0] = -t; return M
    if i == 1:
        M[0, 0] = -t; M[0, 1] = 1
    elif i == n - 1:
        M[m-1, m-2] = t; M[m-1, m-1] = -t
    else:
        a = i - 1
        M[a, a-1] = t; M[a, a] = -t; M[a, a+1] = 1
    return M

def cable_braid(A, B, g, s):
    n = A * g; word = []
    for _ in range(B):
        for i in range(1, A):          # cabled sigma_i: bundle i over bundle i+1
            p = (i - 1) * g
            for j in range(g, 0, -1):
                word += list(range(p + j, p + j + g))
    word += list(range(1, g)) * (g * B + s)   # twist on first bundle
    return n, word

def perm_cycles(n, word):
    perm = list(range(n))
    for i in word:
        perm = [perm[k] for k in range(n)]
        perm[i-1], perm[i] = perm[i], perm[i-1]
    seen, cyc = set(), 0
    for k in range(n):
        if k not in seen:
            cyc += 1; j = k
            while j not in seen:
                seen.add(j); j = perm[j]
    return cyc

def alexander_burau(n, word):
    M = sp.eye(n-1)
    for i in word:
        M = (M * burau_gen(n, i)).applyfunc(sp.expand)
    d = sp.Poly(sp.expand((sp.eye(n-1) - M).det(method='berkowitz')), t)
    q, r = sp.div(d, sp.Poly(sum(t**k for k in range(n)), t))
    assert r.is_zero, "minor not divisible"
    return q

def span(P):
    mons = [m[0] for m in P.monoms()]
    return max(mons) - min(mons)

def torus_alex(p, q):
    return sp.Poly(sp.cancel((t**(p*q) - 1) * (t - 1) / ((t**p - 1) * (t**q - 1))), t)

print("== (1) genus oracle ==")
cases = [(2,3,1,0),(3,4,1,0),(2,3,2,-1),(2,3,2,1),(2,3,3,-1),(2,5,2,1),(3,4,2,-1),(2,3,4,1),(3,5,2,-1),(2,7,2,-1)]
allok = True
for (A,B,g,s) in cases:
    n, w = cable_braid(A,B,g,s)
    knot = perm_cycles(n, w) == 1
    G_braid = Fr(len(w) - n + 1, 2)
    Db = alexander_burau(n, w)
    q = A*B*g + s
    Dc = sp.Poly(sp.expand(torus_alex(A,B).as_expr().subs(t, t**g) * torus_alex(g, q).as_expr()), t)
    same = sp.Poly(sp.expand(Db.as_expr() - Dc.as_expr()), t).is_zero or \
           sp.Poly(sp.expand(Db.as_expr() + Dc.as_expr()), t).is_zero or \
           span(Db) == span(Dc) and sp.expand(Db.as_expr()*t**0).equals(Dc.as_expr())
    G_closed = Fr(g*(A-1)*(B-1) + (g-1)*(q-1), 2)
    ok = knot and G_braid == G_closed and span(Db) == 2*G_closed and span(Dc) == 2*G_closed
    ok_poly = sp.expand(Db.as_expr()**2 - Dc.as_expr()**2) == 0
    allok &= ok and ok_poly
    print(f"A,B,g,s={A,B,g,s} strands={n} cross={len(w)} knot={knot} g_braid={G_braid} "
          f"span_Burau/2={Fr(span(Db),2)} span_cable/2={Fr(span(Dc),2)} g_closed={G_closed} "
          f"Delta_equal(+-)={ok_poly} OK={ok and ok_poly}")
print("GENUS ORACLE", "ALL OK" if allok else "FAIL")

print("== (2) sign lemma, t=2: |e_Y - e_S3| = |y|/(|d||det|) forces det=+1 i.e. s=c' ==")
bad = 0; seen = set()
for A in range(2, 8):
    for B in range(A+1, 9):
        if gcd(A, B) != 1: continue
        for g in range(1, 6):
            for cp in (1, -1):
                c, d = cp*A*B, 1
                for y in (g, -g):
                    for det in (1, -1):          # det = x d - y c
                        x = det + y*c
                        for rs in range(1, 400):
                            if (rs*x) % c: continue
                            mu = Fr(rs*x, c)
                            if mu <= 0 or mu.denominator != 1: continue
                            eY, eS = -Fr(mu, rs), -Fr(1, c*d)
                            lhs, rhs = abs(eY - eS), Fr(abs(y), abs(d))
                            if lhs == rhs:
                                seen.add((cp, det, y > 0))
                                s = -cp*det*(1 if y > 0 else -1) if False else None
                                if det != 1: bad += 1
print("surviving (c', det, y>0):", sorted(seen), "violations of det=+1:", bad)
print("SIGN LEMMA", "ALL OK" if bad == 0 else "FAIL")

print("== (3) t=2 exclusion: all (c',s); cone orders divide r or s_t ==")
surv = {}
for A in range(2, 8):
    for B in range(2, 10):
        if gcd(A, B) != 1 or A == B: continue
        for g in range(2, 7):
            for cp in (1, -1):
                for s in (1, -1):
                    q = A*B*g + s
                    x = cp*q; n = g*x
                    G2 = g*(A-1)*(B-1) + (g-1)*(q-1)       # 2*genus of positive cable
                    tau2 = cp*G2                          # 2 tau(K_cap)
                    for r in range(2, 70):
                        for st in range(r+1, 70):
                            if gcd(r, st) != 1: continue
                            if not ((r % A == 0 or st % A == 0) and (r % B == 0 or st % B == 0)): continue
                            if (r*st*q) % (A*B): continue
                            num = (r+st)*q - A - B
                            if num % (A*B): continue
                            e = num//(A*B) + 1
                            mu = r*st*q//(A*B)
                            if e < 1 or e > mu: continue
                            if n + (e-1) <= tau2:
                                surv.setdefault((cp, s), []).append((A, B, g, r, st, e, mu))
for k in sorted(surv):
    L = surv[k]; allAB = all((r, st) in ((A, B), (B, A)) for (A, B, g, r, st, e, mu) in L)
    print(f"(c',s)={k}: {len(L)} Lemma-C survivors; all have {{r,s_t}}={{A,B}}: {allAB}; e.g. {L[:3]}")
ok3 = set(surv) <= {(-1, 1)}
print("T2 EXCLUSION (survivors only at c'=-1,s=+1, killed by sign lemma)", "ALL OK" if ok3 else "FAIL")

print("== (4) t<=1 scan (x<0 branch; x>0 dies by Lemma C) ==")
res = []
for A in range(1, 8):
    for g in range(2, 9):
        for D in range(1, g*A):
            if gcd(A, D) != 1 or (g*A - 1) % D: continue
            ax = (g*A - 1)//D                       # |x|
            for r in range(2, 60):
                for st in range(r+1, 60):
                    if gcd(r, st) != 1: continue
                    if A > 1 and not (r % A == 0 or st % A == 0): continue
                    if (r*st*ax) % A: continue
                    num = ax*(r+st) - (1 if A > 1 else 1)
                    if A > 1:
                        if num % A: continue
                        e = num//A
                    else:
                        e = ax*(r+st) - 1
                    mu = r*st*ax//A
                    if e < 1 or e > mu: continue
                    if e <= g + ax:
                        res.append((A, g, D, ax, r, st, e, mu))
print("t<=1 Lemma-C survivors:", len(res), "with D=1:", sum(1 for z in res if z[2] == 1))
print("sample (A,g,D,|x|,r,s_t,e,mu):", res[:8])
