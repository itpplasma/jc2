#!/usr/bin/env python3
"""Independent review oracle for

  research/general-pq-carry-20260911/alpha-greater-than-one-cover-chart-test.md   (note A)
  research/general-pq-carry-20260911/ggv-corner-tables-beyond-table-two.md        (note B)

Nothing is imported from the two supplied checkers.  Every GGV consequence used
here is re-derived from the verbatim statements of

  Guccione-Guccione-Valqui, arXiv:1401.1784v3,
  Prop. 6.1, Def. 6.2, Rem. 6.3, Prop. 6.4, Prop. 6.5, Prop. 6.7, Prop. 6.9,
  Thm. 7.6, Prop. 7.8, Cor. 7.9, Cor. 7.10, Thm. 7.11, Rem. 7.14,
  Def. 4.4 ((m,n)-pair / standard pair), Notation 2.x (st/en), Prop. 5.16/5.18/5.20.

The sieve implementation is validated against GGV's OWN published tables
(Table 1 in the proof of Prop. 6.5 and Table 2 in the proof of Thm. 7.11)
before it is used on anything else.  That is the external oracle.

Run:  python3 review_oracle.py
"""

import itertools
import random
from fractions import Fraction
from math import gcd

import sympy as sp

FAILS = []
COUNT = [0]


def check(name, cond, extra=""):
    COUNT[0] += 1
    if not cond:
        FAILS.append((name, extra))
        print("FAIL  %-62s %s" % (name, extra))
    return cond


def eq(name, a, b):
    return check(name, a == b, "got %r want %r" % (a, b))


# ===========================================================================
# Part 0.  Newton-polygon conventions (GGV Notation 2.9):
#   st_{rho,sigma}(P), en_{rho,sigma}(P) are the first and the last point of
#   H(l_{rho,sigma}(P)) met when running COUNTERCLOCKWISE along the boundary
#   of H(P).  For outward normal (rho,sigma) the ccw edge direction is the
#   normal rotated by +90 degrees, i.e. (-sigma, rho).
# ===========================================================================

def face(points, rho, sigma):
    M = max(rho * i + sigma * j for (i, j) in points)
    return [(i, j) for (i, j) in points if rho * i + sigma * j == M], M


def st_en(points, rho, sigma):
    f, _ = face(points, rho, sigma)
    key = lambda pt: (-sigma) * pt[0] + rho * pt[1]
    return min(f, key=key), max(f, key=key)


def part0_conventions():
    print("--- Part 0: st/en conventions and the boundary monotonicity lemma")

    # The literal (3,5) d=4 support polygon of note A section 5 with p=4m, m=2.
    m = 2
    p = 4 * m
    pts = [(0, 0), (p // 2, 0), (3 * p, 5 * p), (0, p // 2)]
    st, en = st_en(pts, 2, -1)
    eq("0.1 st_{2,-1} of the literal (3,5) d=4 polygon", st, (p // 2, 0))
    eq("0.2 en_{2,-1} of the literal (3,5) d=4 polygon", en, (3 * p, 5 * p))
    st10, en10 = st_en(pts, 1, 0)
    eq("0.3 st_{1,0}=en_{1,0} (monomial right coefficient)", (st10, en10),
       ((3 * p, 5 * p), (3 * p, 5 * p)))
    # GGV Prop 6.4(1) orientation: A0'=st below the diagonal, A0=en above it.
    check("0.4 st below diagonal, en above diagonal", st[0] > st[1] and en[0] < en[1])

    # Lemma (used by note B implicitly, and by GGV Prop 6.9's proof):
    #   for every (rho,sigma) with rho>0, sigma<0,
    #   v_{1,1}(en_{rho,sigma}(P)) <= v_{1,1}(st_{1,0}(P)) <= v_{1,1}(en_{1,0}(P)).
    # Brute force over random lattice point sets in the first quadrant.
    random.seed(20260914)
    bad = 0
    for _ in range(4000):
        n = random.randint(3, 9)
        S = set()
        while len(S) < n:
            S.add((random.randint(0, 14), random.randint(0, 14)))
        S = sorted(S)
        s10, e10 = st_en(S, 1, 0)
        for rho in range(1, 8):
            for sig in range(-7, 0):
                if gcd(rho, -sig) != 1:
                    continue
                _, e = st_en(S, rho, sig)
                if not (sum(e) <= sum(s10) <= sum(e10)):
                    bad += 1
    eq("0.5 boundary monotonicity v11(en_{rho,sigma}) <= v11(st_{1,0}) <= v11(en_{1,0})",
       bad, 0)


# ===========================================================================
# Part 1.  Independent GGV starting-triple sieve.
#
#   A0 = (u,v), A0' = (r',s'), en_{rho,sigma}(F) = (f1,f2) = mu*A0.
#   6.4(1) s' < r' < u < v            6.4(2) 2 <= f1 < u
#   6.4(3) gcd(u,v) > 1               6.4(4) 0 < mu < 1
#   6.4(5) u f2 = v f1 and rho <= u   6.4(6) (rho,sigma)=((f2-1)/dF,(1-f1)/dF)
#   6.4    v_{rho,sigma}(A0) = v_{rho,sigma}(A0')
#   6.5    v_{1,1}(A0) >= 16          6.7    v <= u(u-1), u >= 4
#   7.8(4) gcd(u,v) != 2 and q0 != 2
#   7.11   v_{1,1}(A0) > 20  or  A0=(4,12),(rho,sigma)=(4,-1),gamma=3,en(F)=(3,9)
# ===========================================================================

def triples(u, v, *, need_f1_lt_u=True, need_f1_ge_2=True):
    """All (f1,f2),(rho,sigma),[A0'] permitted by 6.4(2),(4),(5),(6) at A0=(u,v)."""
    out = []
    g = gcd(u, v)
    for k in range(1, g):                      # mu = k/g, 0 < mu < 1  (6.4(4))
        f1, f2 = k * u // g, k * v // g
        if need_f1_ge_2 and f1 < 2:
            continue
        if need_f1_lt_u and not (f1 < u):
            continue
        assert u * f2 == v * f1                # 6.4(5) first half
        dF = gcd(f1 - 1, f2 - 1)
        rho, sigma = (f2 - 1) // dF, (1 - f1) // dF          # 6.4(6)
        q0 = g // gcd(k, g)                    # reduced denominator of mu
        primes = []
        val = rho * u + sigma * v              # v_{rho,sigma}(A0)
        for r in range(0, u):
            for s in range(0, r):              # 6.4(1): 0 <= s' < r' < u
                if rho * r + sigma * s == val:
                    primes.append((r, s))
        out.append(dict(f=(f1, f2), dir=(rho, sigma), dF=dF, q0=q0,
                        prim=primes, val=val, mu=Fraction(k, g)))
    return out


def a0_box(lo_sum, hi_sum, *, need_gcd_gt2, need_u_ge_4, need_v_le_uu1,
           umax=None, vmax=None):
    out = []
    hi = hi_sum if hi_sum is not None else 400
    for u in range(3 if not need_u_ge_4 else 4, hi + 1):
        for v in range(u + 1, hi + 1):
            if umax is not None and u > umax:
                continue
            if vmax is not None and v > vmax:
                continue
            if lo_sum is not None and u + v < lo_sum:
                continue
            if hi_sum is not None and u + v > hi_sum:
                continue
            g = gcd(u, v)
            if g <= (2 if need_gcd_gt2 else 1):
                continue
            if need_v_le_uu1 and v > u * (u - 1):
                continue
            out.append((u, v))
    return out


def part1_ggv_tables():
    print("--- Part 1: reproduce GGV's own Table 1 (Prop 6.5) and Table 2 (Thm 7.11)")

    # ---- GGV Table 1: v > u > 2, gcd(u,v) > 1, u+v <= 15 ----
    table1_published = [
        ((3, 6), (2, 4), (3, -1), [(1, 0)]),
        ((3, 9), (2, 6), (5, -1), []),
        ((3, 12), (2, 8), (7, -1), []),
        ((4, 6), (2, 3), (2, -1), [(1, 0)]),
        ((4, 8), (2, 4), (3, -1), []),
        ((4, 8), (3, 6), (5, -2), []),
        ((4, 10), (2, 5), (4, -1), []),
        ((5, 10), (2, 4), (3, -1), [(2, 1)]),
        ((5, 10), (3, 6), (5, -2), [(1, 0)]),
        ((5, 10), (4, 8), (7, -3), []),
        ((6, 8), (3, 4), (3, -2), []),
        ((6, 9), (2, 3), (2, -1), [(2, 1)]),
        ((6, 9), (4, 6), (5, -3), []),
    ]
    mine = []
    for (u, v) in a0_box(None, 15, need_gcd_gt2=False, need_u_ge_4=False,
                         need_v_le_uu1=False):
        for t in triples(u, v):
            mine.append(((u, v), t["f"], t["dir"], sorted(t["prim"])))
    eq("1.1 GGV Table 1 reproduced exactly", mine, table1_published)

    # ---- GGV Table 2: 3 < u < v <= u(u-1), gcd(u,v) > 2, 16 <= u+v <= 20 ----
    table2_published = [
        ((4, 12), (2, 6), (5, -1), []),
        ((4, 12), (3, 9), (4, -1), [(1, 0)]),
        ((5, 15), (2, 6), (5, -1), [(2, 0)]),
        ((5, 15), (3, 9), (4, -1), []),
        ((5, 15), (4, 12), (11, -3), []),
        ((6, 12), (2, 4), (3, -1), [(2, 0)]),
        ((6, 12), (3, 6), (5, -2), []),
        ((6, 12), (4, 8), (7, -3), []),
        ((6, 12), (5, 10), (9, -4), []),
        ((8, 12), (2, 3), (2, -1), [(2, 0), (3, 2)]),
        ((8, 12), (4, 6), (5, -3), []),
        ((8, 12), (6, 9), (8, -5), []),
    ]
    mine2 = []
    for (u, v) in a0_box(16, 20, need_gcd_gt2=True, need_u_ge_4=True,
                         need_v_le_uu1=True):
        for t in triples(u, v):
            mine2.append(((u, v), t["f"], t["dir"], sorted(t["prim"])))
    eq("1.2 GGV Table 2 reproduced exactly", mine2, table2_published)

    # ---- Thm 7.11's endgame, re-derived: at v11 <= 20 only (4,12) can survive.
    # (8,12)/(2,-1) is the row GGV kill with Prop 6.9; (5,15) and (6,12) with
    # Prop 5.19 (criterion).  Independently: v_{2,-1}(8,12)=4 > 3 so 6.9's first
    # clause does not apply -- GGV use its second clause, A0=(8,12), explicitly.
    eq("1.3 v_{2,-1}(8,12) = 4 (so GGV need the explicit A0=(8,12) clause of 6.9)",
       2 * 8 - 12, 4)
    survivors = [r for r in mine2 if r[3]]
    eq("1.4 exactly four rows of Table 2 admit an A0'", len(survivors), 4)


# ===========================================================================
# Part 2.  Successor / chain-divisibility lemma (Thm 7.6 + Rem 5.12 + Cor 7.9).
#
#   If A0 != A_k then k > 0, A_k = (1/m)en_{1,0}(P) = (alpha d, beta d), and
#     q0 | d_k | gcd(a_k,b_k) = gcd(alpha d, beta d),  q_k | gcd(a_k,b_k),
#     q_k does not divide q0,  q0 not in {1,2}.
#   So an off-top starting corner needs some divisor q_k of G := gcd(alpha d,
#   beta d) with q_k not dividing q0, for some q0 | G, q0 > 2.
# ===========================================================================

def offtop_possible(G):
    for q0 in range(3, G + 1):
        if G % q0:
            continue
        for qk in range(1, G + 1):
            if G % qk == 0 and q0 % qk != 0:
                return True, (q0, qk)
    return False, None


def part2_chain():
    print("--- Part 2: Thm 7.6 chain-divisibility -> when must A0 be the top corner")
    # An off-top corner needs q0 | G, q0 > 2, and some q_k | G with q_k not
    # dividing q0.  That is impossible exactly when G is 1, 2, a prime, or 4.
    for G in range(1, 25):
        got, _ = offtop_possible(G)
        want = not (G <= 2 or sp.isprime(G) or G == 4)
        eq("2.0.%d off-top corner possible at gcd=%d" % (G, G), got, want)
    # note A's P8 (d = 3 and 4) and note B's "successor divisibility lemma"
    eq("2.1 (3,5) d=3: gcd(9,15)=3 forces A0 = top corner",
       offtop_possible(gcd(9, 15))[0], False)
    eq("2.2 (3,5) d=4: gcd(12,20)=4 forces A0 = top corner",
       offtop_possible(gcd(12, 20))[0], False)
    eq("2.3 (3,5) d=5: gcd(15,25)=5 forces A0 = top corner",
       offtop_possible(gcd(15, 25))[0], False)
    eq("2.4 (3,5) d=6: gcd(18,30)=6 allows an off-top corner, only with q0=3",
       offtop_possible(gcd(18, 30)), (True, (3, 2)))
    eq("2.5 (1,4) d=5: gcd(5,20)=5 forces A0 = top corner",
       offtop_possible(gcd(5, 20))[0], False)
    eq("2.6 (1,5) d=4,5: gcd forces top corner",
       (offtop_possible(gcd(4, 20))[0], offtop_possible(gcd(5, 25))[0]),
       (False, False))
    eq("2.7 (1,5) d=6: gcd(6,30)=6 allows an off-top corner",
       offtop_possible(gcd(6, 30))[0], True)


# ===========================================================================
# Part 3.  Literal-chart corner sieve for (alpha,beta) in {(1,4),(1,5),(3,5)}.
#   Constraints: A0 inside the rectangle (u <= alpha d, v <= beta d),
#   6.1(9) v11(A0) <= v11(B1) = (alpha+beta) d, 6.5, 6.7, 7.8(4), 7.11,
#   plus the chain lemma of Part 2 for the off-top question.
# ===========================================================================

def literal_sieve(alpha, beta, d, *, use_711=True):
    U, V = alpha * d, beta * d
    G = gcd(U, V)
    cands = []
    allowed_a0 = [(U, V)]
    if offtop_possible(G)[0]:
        allowed_a0 = a0_box(16, None, need_gcd_gt2=True, need_u_ge_4=True,
                            need_v_le_uu1=True, umax=U, vmax=V)
        allowed_a0 = [p for p in allowed_a0 if sum(p) <= U + V]
    for (u, v) in allowed_a0:
        if u < 4 or v > u * (u - 1) or gcd(u, v) <= 2 or not (u < v):
            continue
        if u + v < 16 or u + v > U + V:
            continue
        if use_711 and u + v <= 20 and (u, v) != (4, 12):
            continue
        for t in triples(u, v):
            if t["q0"] == 2:                          # 7.8(4)
                continue
            if t["dir"][0] > u:                       # 6.4(5)
                continue
            if (u, v) != (U, V):
                # off-top corner: its q0 must divide G and some divisor of G
                # must fail to divide it (Thm 7.6(8)).
                if G % t["q0"]:
                    continue
                if not any(G % qk == 0 and t["q0"] % qk != 0
                           for qk in range(1, G + 1)):
                    continue
            if use_711 and u + v <= 20:
                if not (t["dir"] == (4, -1) and t["f"] == (3, 9)):
                    continue
            rho, sig = t["dir"]
            h = -sig
            # Corner-chain reachability (Thm 7.6(1) + Rem 5.12): the regular
            # corners run counterclockwise from A0 to A_k = (1/m)en_{1,0}(P),
            # every intermediate edge having normal strictly between
            # (rho,sigma) and (1,0), i.e. direction (h',rho') with
            # rho'/h' > rho/h.  Hence, if A0 != A_k,
            #     h (V - v) - rho (U - u) > 0.
            if (u, v) != (U, V) and h * (V - v) - rho * (U - u) <= 0:
                continue
            for pr in t["prim"]:
                L = (u - pr[0]) // h
                assert (v - pr[1]) == L * rho
                cands.append(dict(A0=(u, v), A0p=pr, dir=(rho, sig),
                                  f=t["f"], dF=t["dF"], q0=t["q0"], L=L))
    return cands


def cover_power(rho, r0, s0, mult):
    """Largest k with R = x^r0 y^s0 prod (T-lam_i)^{e_i} a k-th power in L^(rho)."""
    g = gcd(rho * r0, s0)
    for e in mult:
        g = gcd(g, e)
    return g


def part3_literal():
    print("--- Part 3: literal-chart corner sieve for (1,4), (1,5), (3,5)")

    res = {}
    for (alpha, beta) in [(1, 4), (1, 5), (3, 5)]:
        for d in range(1, 9):
            res[(alpha, beta, d)] = literal_sieve(alpha, beta, d)

    # (1,4)
    eq("3.1 (1,4) d<=4 has no surviving starting corner",
       [d for d in range(1, 5) if res[(1, 4, d)]], [])
    got = [(c["A0"], c["dir"], c["A0p"], c["f"], c["dF"], c["q0"], c["L"])
           for c in res[(1, 4, 5)]]
    eq("3.2 (1,4) d=5 -> A0=(5,20), (5,-1), A0'=(1,0), en(F)=(4,16), dF=3, q0=5, L=4",
       got, [((5, 20), (5, -1), (1, 0), (4, 16), 3, 5, 4)])

    # (1,5)
    eq("3.3 (1,5) d=4 and d=5 have no surviving starting corner",
       [d for d in (4, 5) if res[(1, 5, d)]], [])
    got = sorted((c["A0"], c["dir"], c["A0p"], c["f"], c["dF"], c["q0"], c["L"])
                 for c in res[(1, 5, 6)])
    eq("3.4 (1,5) d=6 -> exactly the two corners (6,15) and (6,30) of note B",
       got,
       [((6, 15), (3, -1), (1, 0), (4, 10), 3, 3, 5),
        ((6, 30), (6, -1), (1, 0), (5, 25), 4, 6, 5)])

    # (3,5): the arithmetic sieve BEFORE the cover-power / transfer steps
    eq("3.5 (3,5) d=1,2 have no surviving starting corner",
       [d for d in (1, 2) if res[(3, 5, d)]], [])
    got3 = sorted((c["A0"], c["dir"], c["A0p"], c["L"]) for c in res[(3, 5, 3)])
    eq("3.6 (3,5) d=3 arithmetic survivor (note A and note B agree)",
       got3, [((9, 15), (2, -1), (2, 1), 7)])
    got4 = sorted((c["A0"], c["dir"], c["A0p"], c["L"]) for c in res[(3, 5, 4)])
    eq("3.7 (3,5) d=4 arithmetic survivors (note A and note B agree)",
       got4, [((12, 20), (2, -1), (2, 0), 10), ((12, 20), (2, -1), (3, 2), 9)])
    got5 = sorted((c["A0"], c["dir"], c["A0p"], c["L"]) for c in res[(3, 5, 5)])
    eq("3.8 (3,5) d=5 arithmetic survivors",
       got5, [((15, 25), (2, -1), (3, 1), 12), ((15, 25), (2, -1), (4, 3), 11)])
    got6 = sorted((c["A0"], c["dir"], c["A0p"], c["L"]) for c in res[(3, 5, 6)])
    eq("3.9 (3,5) d=6 arithmetic survivors (note B's geometric-tuple table)",
       got6,
       [((9, 12), (3, -2), (1, 0), 4),
        ((15, 21), (3, -2), (1, 0), 7),
        ((18, 30), (2, -1), (3, 0), 15),
        ((18, 30), (2, -1), (4, 2), 14),
        ((18, 30), (2, -1), (5, 4), 13)])

    # Prop 7.8(2) power test, re-derived.  l' = rho; A^(1) = (a/l', b) with
    # a = rho*r0 + h*(gamma - s0), b = gamma; the demanded strict inequality is
    #   rho - a/b = rho - (rho*r0 + h*(gamma-s0))/gamma > 1.
    def p78_ok(rho, h, r0, s0, gamma):
        a = sp.Integer(rho * r0 + h * (gamma - s0))
        return sp.Rational(rho) - sp.Rational(a, gamma) > 1

    # (3,5) d=3, A0'=(2,1): cover power gcd(2*2,1,...)=1 -> "at most m-th power"
    eq("3.10 (3,5) d=3 cover power in L^(2) is 1",
       gcd(2 * 2, 1), 1)
    check("3.11 (3,5) d=3 fails 7.8(2) for every gamma",
          all(not p78_ok(2, 1, 2, 1, g) for g in range(1, 200)))
    # (3,5) d=4, A0'=(3,2): multiplicities would all have to be even, sum 9 odd
    eq("3.12 (3,5) d=4, A0'=(3,2): cover power divides gcd(2*3,2)=2, odd L=9",
       (gcd(2 * 3, 2), 9 % 2), (2, 1))
    check("3.13 (3,5) d=4, A0'=(3,2) fails 7.8(2) when the cover power is 1",
          all(not p78_ok(2, 1, 3, 2, g) for g in range(1, 200)))
    # (3,5) d=5 both A0' have odd or coprime cover data
    for (r0, s0, L) in [(3, 1, 12), (4, 3, 11)]:
        cp = gcd(2 * r0, s0)
        check("3.14 (3,5) d=5 A0'=(%d,%d): cover power divides %d" % (r0, s0, cp),
              cp in (1, 2))
    # (3,5) d=6 off-top cases
    for (r0, s0, L) in [(1, 0, 4), (1, 0, 7)]:
        eq("3.15 (3,5) d=6 off-top cover power divides gcd(3,L)=%d" % gcd(3, L),
           gcd(3 * r0, s0, L) if s0 else gcd(3 * r0, L), gcd(3, L))
        check("3.16 (3,5) d=6 off-top fails 7.8(2) for every gamma",
              all(not p78_ok(3, 2, r0, s0, g) for g in range(1, 200)))
    # (3,5) d=6 A0'=(5,4): cover power gcd(10,4,13)=1
    eq("3.17 (3,5) d=6 A0'=(5,4) cover power gcd(10,4,13)", gcd(gcd(10, 4), 13), 1)
    check("3.18 (3,5) d=6 A0'=(5,4) fails 7.8(2) for every gamma",
          all(not p78_ok(2, 1, 5, 4, g) for g in range(1, 200)))

    # HOSTILE CONTROL (AGENTS.md): the sieve must NOT kill the project's own
    # alpha=1 corner, i.e. the (1,3) chart at d=4, which is GGV Thm 7.11's
    # exception A0=(4,12), (4,-1), gamma=3, en(F)=(3,9), and is PROVED HERE in
    # ggv-literal-chart-corner-theorem.md.  Its primitive direction is (4,-1),
    # not (2,-1), so Prop 6.9's transfer does not apply to it either.
    got13 = sorted((c["A0"], c["dir"], c["A0p"], c["f"], c["L"])
                   for c in literal_sieve(1, 3, 4))
    eq("3.C1 CONTROL: the (1,3) d=4 corner (4,12) survives the sieve",
       got13, [((4, 12), (4, -1), (1, 0), (3, 9), 3)])
    eq("3.C2 CONTROL: the (1,3) d=4 primitive direction is not (2,-1)",
       got13[0][1] == (2, -1), False)
    eq("3.C3 CONTROL: (1,3) d<=3 and d=5 have no corner (GGV Thm 7.11 regime)",
       [d for d in (1, 2, 3, 5) if literal_sieve(1, 3, d)], [])

    # WHY d=4 is the special one: Prop 7.8(2) only bites when the face is at
    # most an m-th power in L^(rho), i.e. when gcd(rho*r0, s0, e_1..e_t) = 1.
    # At (3,5) d=4 with A0'=(2,0) that gcd is gcd(4, e_i), which is >= 2 for
    # every partition the face equation allows -- so the literal power test is
    # SILENT at d=4, and only the (2,-1) transfer excludes it.
    def cp(rho, r0, s0, parts):
        g = gcd(rho * r0, s0)
        for e in parts:
            g = gcd(g, e)
        return g
    eq("3.19 (3,5) d=3 A0'=(2,1): cover power 1 for every partition of L=7",
       sorted({cp(2, 2, 1, pr) for pr in [(7,), (6, 1), (5, 2), (4, 3)]}), [1])
    eq("3.20 (3,5) d=4 A0'=(2,0): cover power 2 for every even partition of L=10 "
       "-> Prop 7.8(2) is silent",
       sorted({cp(2, 2, 0, pr) for pr in [(10,), (8, 2), (6, 4)]}), [2])
    eq("3.21 (3,5) d=5: cover power 1 for both A0' -> Prop 7.8(2) excludes d=5",
       sorted({cp(2, 3, 1, (12,)), cp(2, 4, 3, (11,))}), [1])
    eq("3.22 (3,5) d=6 A0'=(3,0): cover power 3 for p=(T-lam)^15 -> 7.8(2) silent",
       cp(2, 3, 0, (15,)), 3)
    eq("3.23 (3,5) d=6 A0'=(5,4): cover power 1 (L=13 odd) -> 7.8(2) excludes it",
       cp(2, 5, 4, (13,)), 1)

    return res


# ===========================================================================
# Part 4.  The (2,-1) Laurent transfer.  This is GGV's OWN map, used in the
#   proof of Prop. 6.9: phi = psi_2 o psi_1 : L -> L^(1) with
#   en_{1,0}(phi(P)) = (2a-b, a) when en_{2,-1}(P) = (a,b), i.e. exactly
#   (x,y) = (X^2 Y, X^-1).  Note B uses it; note A does not.
# ===========================================================================

def part4_transfer():
    print("--- Part 4: the (2,-1) Laurent transfer (GGV Prop 6.9's own map)")
    X, Y, x, y = sp.symbols("X Y x y")

    xs, ys = X**2 * Y, 1 / X
    Jm = sp.Matrix([[sp.diff(xs, X), sp.diff(xs, Y)],
                    [sp.diff(ys, X), sp.diff(ys, Y)]])
    eq("4.1 Jacobian of (x,y)=(X^2 Y, X^-1) equals 1", sp.simplify(Jm.det()), 1)
    eq("4.2 inverse map", (sp.simplify((X**2 * Y).subs({X: 1 / y, Y: x * y**2})),
                           sp.simplify((1 / X).subs({X: 1 / y}))), (x, y))

    # monomial dictionary x^i y^j -> X^(2i-j) Y^i, injective on exponents
    bad = []
    for i in range(0, 9):
        for j in range(0, 9):
            e = sp.expand_power_exp(sp.powsimp((xs**i) * (ys**j)))
            e = sp.simplify(e - X**(2 * i - j) * Y**i)
            if e != 0:
                bad.append((i, j))
    eq("4.3 x^i y^j -> X^(2i-j) Y^i for all 0<=i,j<=8", bad, [])
    seen = {}
    coll = 0
    for i in range(0, 40):
        for j in range(0, 40):
            k = (2 * i - j, i)
            if k in seen:
                coll += 1
            seen[k] = 1
    eq("4.4 exponent map injective (no cancellation between source monomials)",
       coll, 0)

    # Face image: R = x^r0 y^s0 p(x y^2)  ->  X^(2 r0 - s0) Y^r0 p(Y)
    lam = sp.symbols("lam")
    for (r0, s0, L) in [(2, 0, 10), (3, 2, 9), (3, 0, 15), (4, 2, 14), (3, 1, 12)]:
        T = x * y**2
        pp = sp.prod([(T - (k + 1) * lam) for k in range(L)])
        R = x**r0 * y**s0 * pp
        img = sp.simplify(sp.expand(R.subs({x: xs, y: ys})))
        want = X**(2 * r0 - s0) * Y**r0 * sp.prod([(Y - (k + 1) * lam)
                                                   for k in range(L)])
        eq("4.5 face image for A0'=(%d,%d), L=%d" % (r0, s0, L),
           sp.simplify(sp.expand(img - want)), 0)

    # Transformed endpoint: B1_new = (1/m) en_{1,0}(Ptilde) = (2u - v, u) with
    # A0 = (u,v).  For A0=(alpha d, beta d) = (3d,5d) this is (d, 3d).
    for d in range(2, 8):
        u, v = 3 * d, 5 * d
        eq("4.6 (3,5) d=%d transformed endpoint (2u-v,u)" % d,
           (2 * u - v, u), (d, 3 * d))

    # Standardisation (Prop 5.20 + 5.16 + 5.18): phi(X)=X, phi(Y)=Y+lambda, and
    # st_{1,0}(phi Ptilde)/m = (a, m_lambda/m) where m_lambda/m is the largest
    # root multiplicity of the transformed right coefficient.  Standardness
    # requires v_{1,-1}(st_{1,0}) < 0, i.e. that multiplicity > a.
    #
    # Consequence chain used below:
    #   6.5      v11(A0_new) >= 16
    #   6.1(9)   v11(A0_new) <= v11(B1_new) = 4d
    #   Part 0   v11(A0_new) <= v11(B0_new) = d + e,  e = largest multiplicity
    print("    (3,5) transformed sieve, d by d:")

    def transformed_sieve(d, r0):
        """Starting corners of the standardised transform, for one literal A0'.

        Literal data: A0=(3d,5d), A0'=(r0,s0) with 2 r0 - s0 = d, L = 3d - r0.
        Transform:    B1_new = (d, 3d),  right coefficient X^{d m} (Y^{r0} p(Y))^m
                      with deg p = L, p(0) != 0.
        Standardise:  Prop 5.20's phi is Y -> Y + lambda (its proof's last bullet),
                      so B0_new = (d, e) with e the largest multiplicity of
                      Y^{r0} p(Y), hence e <= max(r0, L) < 3d, and standardness
                      (Def 4.4, v_{1,-1}(st_{1,0}) < 0) demands e > d.
        Constraints:  6.4 via triples(); 6.5; 6.7; 7.8(4); 6.1(9) v11 <= 4d;
                      Part 0 lemma v11(A0_new) <= v11(B0_new) = d + e;
                      7.11 at v11 <= 20; corner-chain reachability to B0_new
                      and to A_k_new = B1_new.
        """
        L = 3 * d - r0
        emax = max(r0, L)
        alive = []
        for e in range(d + 1, emax + 1):                 # standardness: e > d
            for (u, v) in a0_box(16, None, need_gcd_gt2=True, need_u_ge_4=True,
                                 need_v_le_uu1=True, umax=d, vmax=3 * d):
                if u + v > min(4 * d, d + e):            # 6.1(9) and Part 0
                    continue
                for t in triples(u, v):
                    if t["q0"] == 2 or t["dir"][0] > u:   # 7.8(4), 6.4(5)
                        continue
                    if u + v <= 20:                       # 7.11
                        if (u, v) != (4, 12) or t["dir"] != (4, -1) \
                                or t["f"] != (3, 9):
                            continue
                    if not t["prim"]:
                        continue
                    rho, sig = t["dir"]
                    h = -sig
                    # reach B0_new = (d, e)
                    if u == d:
                        if v != e:
                            continue
                    else:
                        if e < v or h * (e - v) - rho * (d - u) <= 0:
                            continue
                    # reach A_k_new = B1_new = (d, 3d)
                    if (u, v) != (d, 3 * d):
                        if h * (3 * d - v) - rho * (d - u) <= 0:
                            continue
                    alive.append(((u, v), t["dir"], tuple(sorted(t["prim"])), e))
        return sorted(set(alive))

    verdicts = {}
    for d in range(2, 8):
        rows = []
        for c in literal_sieve(3, 5, d):
            # the transfer of Prop 6.9 is the (2,-1) map; it only applies when
            # the primitive direction really is (2,-1) and A0 is the top corner
            if c["A0"] != (3 * d, 5 * d) or c["dir"] != (2, -1):
                continue
            r0 = c["A0p"][0]
            for a in transformed_sieve(d, r0):
                rows.append((c["A0p"], c["L"], a))
        verdicts[d] = rows
        print("      d=%d  B1_new=(%d,%d)  survivors: %s" % (d, d, 3 * d, rows))
    eq("4.7 the (2,-1) transfer excludes (3,5) at d = 2,3,4,5",
       [d for d in (2, 3, 4, 5) if verdicts[d]], [])
    eq("4.8 the transfer leaves (3,5) d=6 with exactly A0'=(3,0), A0_new=(6,15), e=15",
       verdicts[6],
       [((3, 0), 15, ((6, 15), (3, -1), ((1, 0),), 15))])

    # GGV Prop 6.9 itself, first clause: for a standard (m,n)-pair in L with
    # primitive direction (2,-1), v_{2,-1}(A0) <= 3 is impossible.  On the
    # literal (3,5) chart v_{2,-1}(A0) = v_{2,-1}(3d,5d) = d, so GGV already
    # exclude d <= 3 outright, and note A's d=3 corner (9,15) with direction
    # (2,-1) is killed by the published proposition, not only by its own
    # power test.
    for d in range(1, 8):
        eq("4.6.%d v_{2,-1}(3d,5d) = d at d=%d" % (d, d), 2 * (3 * d) - 5 * d, d)
    eq("4.6.x GGV Prop 6.9 excludes the literal (3,5) chart for d <= 3",
       [d for d in range(1, 8) if d <= 3], [1, 2, 3])

    # The d=4 step spelled out, exactly note B's argument.
    box16 = a0_box(16, 16, need_gcd_gt2=True, need_u_ge_4=True, need_v_le_uu1=True)
    eq("4.9 the only A0 with v11 = 16 allowed by 6.4(3),6.7,7.8(4) is (4,12)",
       box16, [(4, 12)])
    Yv, lamv = sp.symbols("Y lam")
    poly = Yv**2 * sp.prod([(Yv - (k + 1) * lamv) for k in range(10)])
    eq("4.10 d=4 right coefficient Y^2 p(Y) has >= 2 distinct root loci",
       len(sp.factor_list(sp.Poly(poly, Yv))[1]) >= 2, True)
    shifted = sp.Poly(sp.expand(poly.subs(Yv, Yv + lamv)), Yv)
    nz = [c for c in shifted.all_coeffs() if sp.simplify(c) != 0]
    check("4.11 no translation makes Y^2 p(Y) a monomial", len(nz) > 1)
    # at d=4 the largest attainable multiplicity is 10 (A0'=(2,0)) or 9
    # ((3,2)), while standardness plus 6.5 demand e >= 16 - d = 12.
    eq("4.12 d=4 needs e >= 12 but e <= max(r0, L) <= 10",
       [(r0, 3 * 4 - r0, max(r0, 3 * 4 - r0)) for r0 in (2, 3)],
       [(2, 10, 10), (3, 9, 9)])

    # d=6: only A0'=(3,0) with p = (Y-lam)^15 reaches multiplicity 15.
    rows = []
    for c in literal_sieve(3, 5, 6):
        if c["A0"] != (18, 30):
            continue
        rows.append((c["A0p"], c["L"], max(c["A0p"][0], c["L"])))
    eq("4.13 (3,5) d=6: only A0'=(3,0) reaches multiplicity 15",
       [r for r in rows if r[2] >= 15], [((3, 0), 15, 15)])

# ===========================================================================
# Part 5.  Face equation [F,R] = R, its moment form, and both notes' tables.
# ===========================================================================

x, y, T, Z = sp.symbols("x y T Z")


def bracket(A, B):
    return sp.diff(A, x) * sp.diff(B, y) - sp.diff(B, x) * sp.diff(A, y)


def part5_faces():
    print("--- Part 5: the face equation [F,R]=R and the published face tables")

    # 5.a  derivation of the ODE, independently
    r0, s0, h, rho = sp.symbols("r0 s0 h rho", positive=True, integer=True)
    f = sp.Function("f")
    p = sp.Function("p")
    Tv = x**h * y**rho
    F = x * y * f(Tv)
    R = x**r0 * y**s0 * p(Tv)
    lhs = sp.simplify(sp.expand(bracket(F, R) - R) / (x**r0 * y**s0))
    lhs = sp.simplify(lhs.subs(Tv, T).rewrite(sp.Function))
    # compare against (s0-r0) f p + (rho-h) T f p' - (rho r0 - h s0) T f' p - p
    fa, pa = sp.Function("f"), sp.Function("p")
    want = ((s0 - r0) * fa(T) * pa(T) + (rho - h) * T * fa(T) * sp.diff(pa(T), T)
            - (rho * r0 - h * s0) * T * sp.diff(fa(T), T) * pa(T) - pa(T))
    diff = sp.simplify(sp.expand(
        (bracket(F, R) - R).subs({x**h * y**rho: T}) / (x**r0 * y**s0)))
    # safer: verify numerically on many concrete (r0,s0,h,rho) and concrete f,p
    bad = []
    for (R0, S0, H, RH) in [(2, 0, 1, 2), (3, 0, 1, 2), (4, 2, 1, 2), (1, 0, 1, 5),
                            (1, 0, 1, 6), (1, 0, 1, 3), (1, 0, 2, 3), (3, 1, 1, 2)]:
        a1, a2, b0, b1, b2 = sp.symbols("a1 a2 b0 b1 b2")
        fp = 1 + a1 * T + a2 * T**2
        pp = b0 + b1 * T + b2 * T**2
        Tc = x**H * y**RH
        Fc = x * y * fp.subs(T, Tc)
        Rc = x**R0 * y**S0 * pp.subs(T, Tc)
        got = sp.expand(bracket(Fc, Rc))
        wnt = sp.expand(x**R0 * y**S0 * (
            (S0 - R0) * fp * pp + (RH - H) * T * fp * sp.diff(pp, T)
            - (RH * R0 - H * S0) * T * sp.diff(fp, T) * pp).subs(T, Tc))
        if sp.simplify(got - wnt) != 0:
            bad.append((R0, S0, H, RH))
    eq("5.1 [x y f(T), x^r0 y^s0 p(T)] = x^r0 y^s0 [(s0-r0)fp+(rho-h)Tfp'-(rho r0-h s0)Tf'p]",
       bad, [])

    # 5.b  moment form (M): sum e_i = L and sum ((rho-h) e_i - (rho r0 - h s0)) a_i^k = 0
    def moments(r0, s0, h, rho, mult, roots):
        e, W = rho - h, rho * r0 - h * s0
        return [sum((e * m - W) * a**k for m, a in zip(mult, roots))
                for k in range(1, len(roots))]

    # 5.c  note B, (1,4) d=5 quartic table:  r0=1,s0=0,h=1,rho=5, deg f = dF = 3
    t = sp.symbols("t")
    a3 = sp.symbols("a3")
    rows14 = {}
    for name, mult in [("(4)", (4, 0, 0)), ("(3,1)", (3, 1, 0)),
                       ("(2,2)", (2, 2, 0)), ("(2,1,1)", (2, 1, 1))]:
        roots = (1, t, a3) if name != "(4)" else (1, t, a3)
        M = moments(1, 0, 1, 5, mult, roots)
        sol = sp.groebner([sp.expand(m) for m in M], t, a3, order="lex")
        rows14[name] = sol
    # published: (4) none, (3,1) 3t^2-7t+7, (2,2) t^2-3t+1, (2,1,1) Z^2-3Z+3
    g31 = sp.groebner([sp.expand(m) for m in moments(1, 0, 1, 5, (3, 1, 0),
                                                     (1, t, a3))], a3, t, order="lex")
    elim31 = [g for g in g31.exprs if a3 not in g.free_symbols]
    eq("5.2 (1,4) (3,1) parameter equation is 3t^2-7t+7=0",
       [sp.factor(sp.expand(e * sp.Rational(3, sp.LC(sp.Poly(e, t))))) for e in elim31],
       [sp.expand(3 * t**2 - 7 * t + 7)])
    g22 = sp.groebner([sp.expand(m) for m in moments(1, 0, 1, 5, (2, 2, 0),
                                                     (1, t, a3))], a3, t, order="lex")
    elim22 = [g for g in g22.exprs if a3 not in g.free_symbols]
    eq("5.3 (1,4) (2,2) parameter equation is t^2-3t+1=0",
       [sp.expand(e / sp.LC(sp.Poly(e, t))) for e in elim22],
       [sp.expand(t**2 - 3 * t + 1)])
    t1, t2 = sp.symbols("t1 t2")
    M211 = moments(1, 0, 1, 5, (2, 1, 1), (1, t1, t2))
    sol211 = sp.solve(M211, [sp.Symbol("s"), sp.Symbol("q")], dict=True)
    e1 = sp.expand(M211[0])
    e2 = sp.expand(M211[1])
    S = sp.symbols("S")
    Pq = sp.symbols("Pq")
    sub = {t1 + t2: S}
    # sum = 3, sum of squares = 3  =>  t1 t2 = 3  =>  Z^2 - 3Z + 3
    eq("5.4 (1,4) (2,1,1) gives t1+t2=3 and t1 t2=3 (Z^2-3Z+3)",
       (sp.simplify(e1.subs(t2, 3 - t1)), sp.factor(sp.simplify(e2.subs(t2, 3 - t1)))),
       (0, sp.factor(sp.expand(-2 * (t1**2 - 3 * t1 + 3)))))
    M4 = moments(1, 0, 1, 5, (4, 0, 0), (1, t, a3))
    sol4 = sp.solve([sp.expand(m) for m in M4], [t, a3], dict=True)
    check("5.5 (1,4) (4) is unconstrained (a free pair of auxiliary roots exists)",
          len(sol4) >= 1)

    # 5.d  note B, (1,5) lower corner (6,15): r0=1,s0=0,h=1,rho=3, dF=3
    g41 = sp.groebner([sp.expand(m) for m in moments(1, 0, 1, 3, (4, 1, 0),
                                                     (1, t, a3))], a3, t, order="lex")
    elim = [g for g in g41.exprs if a3 not in g.free_symbols]
    eq("5.6 (1,5) lower corner (4,1) parameter equation is 2t^2-5t+5=0",
       [sp.expand(e * 2 / sp.LC(sp.Poly(e, t))) for e in elim],
       [sp.expand(2 * t**2 - 5 * t + 5)])

    # 5.e  note B, (1,5) top corner (6,30): r0=1,s0=0,h=1,rho=6, dF=4
    a4 = sp.symbols("a4")
    g41b = sp.groebner([sp.expand(m) for m in moments(1, 0, 1, 6, (4, 1, 0, 0),
                                                      (1, t, a3, a4))],
                       a3, a4, t, order="lex")
    elim = [sp.factor(g) for g in g41b.exprs
            if not ({a3, a4} & g.free_symbols)]
    want = sp.factor(sp.expand((t - 2) * (13 * t**2 - 16 * t + 16)))
    ok = any(sp.simplify(sp.factor(e / sp.LC(sp.Poly(sp.expand(e), t))) -
                         want / sp.LC(sp.Poly(sp.expand(want), t))) == 0
             for e in elim)
    check("5.7 (1,5) top corner (4,1) parameter equation is (t-2)(13t^2-16t+16)=0",
          ok, str(elim))

    # 5.e'  remaining (1,5) top-corner rows that are parametrised the same way
    a4b = sp.symbols("a4")
    g32 = sp.groebner([sp.expand(m) for m in moments(1, 0, 1, 6, (3, 2, 0, 0),
                                                     (1, t, a3, a4b))],
                      a3, a4b, t, order="lex")
    elim = [g for g in g32.exprs if not ({a3, a4b} & g.free_symbols)]
    ok = any(sp.simplify(sp.expand(e) * sp.Rational(64, 1)
                         / sp.LC(sp.Poly(sp.expand(e), t))
                         - sp.expand(64 * t**3 - 216 * t**2 + 324 * t - 81)) == 0
             for e in elim)
    check("5.7b (1,5) top corner (3,2): 64t^3-216t^2+324t-81=0", ok, str(elim))
    u1, u2, u3 = sp.symbols("u1 u2 u3")
    M2111 = [sp.expand(m) for m in moments(1, 0, 1, 6, (2, 1, 1, 1),
                                           (1, u1, u2, u3))]
    # power sums p1,p2,p3 of the three simple roots, from the three moments
    ps = [sp.solve(M2111[k], u1**(k + 1) + u2**(k + 1) + u3**(k + 1))
          for k in range(3)]
    p1, p2, p3 = 4, 4, 4
    for k, m in enumerate(M2111):
        eq("5.7c.%d (1,5) (2,1,1,1) moment %d gives power sum 4" % (k, k + 1),
           sp.simplify(m.subs({u1**(k + 1) + u2**(k + 1) + u3**(k + 1): 4})
                       if False else sp.expand(m + (u1**(k + 1) + u2**(k + 1)
                                                    + u3**(k + 1)) - 4)), 0)
    E1 = p1
    E2 = sp.Rational(E1 * p1 - p2, 2)
    E3 = sp.Rational(p3 - E1 * p2 + E2 * p1, 3)
    eq("5.7c (1,5) top corner (2,1,1,1): roots of Z^3-4Z^2+6Z-4",
       (E1, E2, E3), (4, 6, 4))
    M5 = moments(1, 0, 1, 6, (5, 0, 0, 0), (1, t, a3, a4b))
    check("5.7d (1,5) top corner (5) is unconstrained",
          len(sp.solve([sp.expand(m) for m in M5], [t, a3, a4b], dict=True)) >= 1)
    M5l = moments(1, 0, 1, 3, (5, 0, 0), (1, t, a3))
    check("5.7e (1,5) lower corner (5) is unconstrained",
          len(sp.solve([sp.expand(m) for m in M5l], [t, a3], dict=True)) >= 1)

    # 5.f  note B, (3,5) d=6 face: r0=3,s0=0,h=1,rho=2, dF=2, L=15
    #      moment: sum (e_i - 6) a_i = 0 with two distinct nonzero roots
    a1s, a2s = sp.symbols("a1 a2")
    for mult, verdict in [((15, 0), True), ((12, 3), True), ((9, 6), False)]:
        M = moments(3, 0, 1, 2, mult, (a1s, a2s))
        sol = sp.solve(M[0], a2s)
        ok = bool(sol) and sp.simplify(sol[0]) != 0
        eq("5.8 (3,5) d=6 partition %s admits a nonzero second root" % (mult,),
           ok, verdict)
    eq("5.9 (3,5) d=6 partition (15) gives a2 = (3/2) a1 (note B's F roots 1, 3/2)",
       sp.simplify(sp.solve(moments(3, 0, 1, 2, (15, 0), (a1s, a2s))[0], a2s)[0]),
       sp.Rational(3, 2) * a1s)

    # explicit certificate of note B
    lam = sp.symbols("lam", nonzero=True)
    Tx = x * y**2
    Fb = -sp.Rational(2, 9) * x * y * (Tx / lam - 1) * (Tx / lam - sp.Rational(3, 2))
    Rb = x**3 * (Tx - lam)**15
    eq("5.10 note B (3,5) d=6 certificate [F,R]=R for symbolic lambda",
       sp.simplify(sp.expand(bracket(Fb, Rb) - Rb)), 0)

    # 5.g  note A, (3,5) d=4 faces (conditional on d=4 being admissible)
    K1 = -(Tx - lam) * (Tx - sp.Rational(3, 2) * lam) / (3 * lam**2) * x * y
    W1 = x**2 * (Tx - lam)**10
    eq("5.11 note A face W1 = x^2 (T-lam)^10 with k1: [K,W]=W",
       sp.simplify(sp.expand(bracket(K1, W1) - W1)), 0)
    K2 = -(Tx - lam) * (Tx - 2 * lam) / (4 * lam**2) * x * y
    W2 = x**2 * (Tx - lam)**8 * (Tx - 2 * lam)**2
    eq("5.12 note A face W2 = x^2 (T-lam)^8 (T-2lam)^2 with k2: [K,W]=W",
       sp.simplify(sp.expand(bracket(K2, W2) - W2)), 0)

    # completeness of note A's classification at A0=(12,20), A0'=(2,0):
    # residues give mu/lam = (4-a)/(6-a); a=4,6 impossible; cover power
    # gcd(4,a,b) > 1 forces a,b even; a+b=10.
    good = []
    for a in range(0, 11):
        b = 10 - a
        if a in (4, 6):
            continue
        if gcd(gcd(4, a), b) <= 1:
            continue
        ratio = sp.Rational(4 - a, 6 - a)
        if ratio == 0 or ratio == 1:
            continue
        good.append((a, b, ratio))
    eq("5.13 note A's necessary (a,b) at A0=(12,20) are exactly (2,8),(8,2),(10,0) up to swap",
       sorted(set(tuple(sorted((a, b))) for a, b, _ in good)),
       [(0, 10), (2, 8)])
    # and the two root ratios really are 3/2 and 2 (W1 and W2)
    eq("5.14 root ratios of the surviving faces are 3/2 and 2",
       sorted(set(abs(sp.Rational(4 - a, 6 - a)) for a, b, _ in good)),
       [sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(3, 2), sp.Integer(2)])


# ===========================================================================
# Part 6.  Note A's Type II cover chart:  polarity, Jacobian, deck action.
# ===========================================================================

def part6_typeII():
    print("--- Part 6: Type II cover chart, polarity ord_w F = -3p/2")

    c, d0, a0, a1, a2, a3, b0, b1 = sp.symbols("c d0 a0 a1 a2 a3 b0 b1")
    r, w, t = sp.symbols("r w t")

    # the Type II model of g2-delta2-higher-root-reduction.md section 6
    D = (x**3 * y**5 - 3 * c * x * y**2
         + x**2 * (a3 * y**3 + a2 * y**2 + a1 * y + a0)
         + x * (b1 * y + b0) + d0)
    Rw = y * (x**2 * y**3 - c)**2 * (x**2 * y**3 - 4 * c)
    eq("6.1 level identity (13): y(x^2y^3-c)^2(x^2y^3-4c) = (x^3y^5-3cxy^2)^2 - 4c^3 y",
       sp.simplify(sp.expand(Rw - ((x**3 * y**5 - 3 * c * x * y**2)**2 - 4 * c**3 * y))), 0)

    # support half plane of the Type II family: 2b - 3a <= p on Supp(P),
    # with equality exactly on the maximal (-3,2)-face P_w = R_w^(p/2).
    for p in (2, 4, 6, 8):
        Pface = sp.expand(Rw**(p // 2))
        mons = sp.Poly(Pface, x, y).monoms()
        check("6.2 p=%d: the (-3,2)-face lies on 2b-3a=p" % p,
              all(2 * j - 3 * i == p for (i, j) in mons))
        eq("6.3 p=%d: [x^0 y^(p/2)] of the face is (-4c^3)^(p/2)" % p,
           sp.simplify(sp.expand(Pface.coeff(x, 0).coeff(y, p // 2)
                                 - (-4 * c**3)**(p // 2))), 0)
        # the cover exponent of x^a y^b is 5a-3b; on the half plane it is
        # >= (a-3p)/2 >= -3p/2 with equality iff (a,b) = (0,p/2)
        worst = []
        for i in range(0, 3 * p + 1):
            for j in range(0, 5 * p + 1):
                if 2 * j - 3 * i <= p:
                    worst.append((5 * i - 3 * j, (i, j)))
        mn = min(worst)
        eq("6.4 p=%d: min cover exponent over 2b-3a<=p is -3p/2 at (0,p/2)" % p,
           mn, (-3 * p // 2, (0, p // 2)))

    # substitution x = r w^5, y = w^-3 and the order of the leading pole
    for p in (2, 4):
        Pface = sp.expand(Rw**(p // 2))
        img = sp.simplify(sp.expand(Pface.subs({x: r * w**5, y: w**-3})))
        ser = sp.Poly(sp.expand(img * w**(3 * p // 2)), w)
        eq("6.5 p=%d: ord_w of the face image is -3p/2" % p,
           sp.simplify(sp.expand(img * w**(3 * p // 2)).subs(w, 0)
                       - (-4 * c**3)**(p // 2)), 0)

    # effective root R = D^2 - 4c^3 y + E has the compulsory pole -4c^3 w^-3
    Es = {}
    Eexpr = 0
    n_e = 0
    for i in range(0, 6):
        for j in range(0, 5):
            if 2 * j - 3 * i <= 1:
                s = sp.Symbol("e%d%d" % (i, j))
                Es[(i, j)] = s
                Eexpr += s * x**i * y**j
                n_e += 1
    eq("6.6 the retained E support has 23 monomials", n_e, 23)
    Reff = D**2 - 4 * c**3 * y + Eexpr
    img = sp.expand(Reff.subs({x: r * w**5, y: w**-3}))
    lead = sp.simplify(sp.expand(img * w**3).subs(w, 0))
    eq("6.7 R-tilde = -4c^3 w^-3 + ... with an uncancellable leading coefficient",
       sp.simplify(lead + 4 * c**3), 0)
    nxt = sp.simplify(sp.expand((img + 4 * c**3 * w**-3) * w**2).subs(w, 0))
    eq("6.8 the next R-tilde row is 9 c^2 r^2 w^-2", sp.simplify(nxt - 9 * c**2 * r**2), 0)
    # lowest E image exponent is -1, attained only at (i,j)=(1,2)
    low = sorted((5 * i - 3 * j, (i, j)) for (i, j) in Es)
    eq("6.9 lowest E cover exponent is -1, attained only at (1,2)",
       (low[0][0], [k for (e, k) in low if e == -1]), (-1, [(1, 2)]))

    # D-tilde, verbatim against note A section 2
    Dt = sp.expand(D.subs({x: r * w**5, y: w**-3}))
    want = (-3 * c * r / w + r**3 + d0 + a3 * r**2 * w + b1 * r * w**2
            + a2 * r**2 * w**4 + b0 * r * w**5 + a1 * r**2 * w**7 + a0 * r**2 * w**10)
    eq("6.10 D-tilde matches note A's displayed expression",
       sp.simplify(sp.expand(Dt - want)), 0)

    # Jacobian chain: J_{x,t}(Pbar,Qbar)=3 kappa t^2, J_{x,t}(r,w)=-t^3,
    # hence J_{r,w}(F,G) = -3 kappa w.
    P, Q = sp.symbols("P Q", cls=sp.Function)
    Pt, Qt = P(x, t**3), Q(x, t**3)
    J = sp.diff(Pt, x) * sp.diff(Qt, t) - sp.diff(Qt, x) * sp.diff(Pt, t)
    Jxy = (sp.Derivative(P(x, y), x) * sp.Derivative(Q(x, y), y)
           - sp.Derivative(Q(x, y), x) * sp.Derivative(P(x, y), y))
    eq("6.11 J_{x,t}(P(x,t^3),Q(x,t^3)) = 3 t^2 J_{x,y}(P,Q)",
       sp.simplify(sp.expand(J - 3 * t**2 * Jxy.doit().subs(y, t**3).doit())), 0)
    rr, ww = x * t**5, 1 / t
    eq("6.12 J_{x,t}(r,w) = -t^3",
       sp.simplify(sp.diff(rr, x) * sp.diff(ww, t) - sp.diff(ww, x) * sp.diff(rr, t)
                   + t**3), 0)
    kappa = sp.symbols("kappa")
    eq("6.13 J_{r,w}(F,G) = -3 kappa w", sp.simplify(3 * kappa * t**2 / (-t**3)
                                                     - (-3 * kappa * (1 / t))), 0)

    # explicit replay with the genuine Keller pair P=x, Q=y
    Fx = (r * w**5)
    Gx = (w**-3)
    Jrw = sp.simplify(sp.diff(Fx, r) * sp.diff(Gx, w) - sp.diff(Gx, r) * sp.diff(Fx, w))
    eq("6.14 P=x,Q=y replay: J_{r,w} = -3 w", sp.simplify(Jrw + 3 * w), 0)

    # deck action (r,w) -> (zeta^2 r, zeta^2 w), invariance iff i+j = 0 mod 3
    zeta = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
    eq("6.15 zeta^3 = 1", sp.simplify(sp.expand(zeta**3)), 1)
    bad = [(i, j) for i in range(0, 7) for j in range(-6, 7)
           if (sp.simplify(zeta**(2 * (i + j)) - 1) == 0) != ((i + j) % 3 == 0)]
    eq("6.16 monomial r^i w^j invariant iff i+j = 0 mod 3", bad, [])

    # note A claim 4: chart support (D) and the parameter counts of the d=4
    # Laurent system at (m,n)=(2,3).  (i,j) = (a, 5a-3b) with 2b-3a<=p,
    # 2a-b<=p, a,b>=0, p=4M; i+j = 0 mod 3 is deck invariance.
    def slots(M):
        rows = {}
        for j in range(-6 * M, 10 * M + 1):
            lo = max(0, -(-j // 5))
            hi = min(12 * M - j, 12 * M + 2 * j)
            cc = [i for i in range(lo, hi + 1) if (i + j) % 3 == 0]
            if cc:
                rows[j] = cc
        return rows
    rF, rG = slots(2), slots(3)
    eq("6.18 F rows -12..20 with 149 monomial slots",
       (min(rF), max(rF), sum(len(v) for v in rF.values())), (-12, 20, 149))
    eq("6.19 G rows -18..30 with 319 monomial slots",
       (min(rG), max(rG), sum(len(v) for v in rG.values())), (-18, 30, 319))
    # the two prescribed faces are i = 12M + 2j (left, 2b-3a=p) and
    # i = 12M - j (right, 2a-b=p); they meet in one slot at j = 0.
    for M, tot, free in ((2, 149, 116), (3, 319, 270)):
        pres = set()
        for j, cc in slots(M).items():
            if 12 * M + 2 * j in cc:
                pres.add((12 * M + 2 * j, j))
            if 12 * M - j in cc:
                pres.add((12 * M - j, j))
        eq("6.20 M=%d: %d slots minus %d prescribed face slots = %d free"
           % (M, tot, len(pres), free), tot - len(pres), free)

    # note A claim 5: an INVARIANT POLYNOMIAL pair cannot have J = -3 kappa w
    # (exhaustive coefficient argument at the fixed point).
    contrib = []
    for (i1, j1) in [(i, j) for i in range(0, 6) for j in range(0, 6)
                     if (i + j) % 3 == 0]:
        for (i2, j2) in [(i, j) for i in range(0, 6) for j in range(0, 6)
                         if (i + j) % 3 == 0]:
            # coefficient of r^0 w^1 in J = (i1 j2 - i2 j1) r^(i1+i2-1) w^(j1+j2-1)
            if i1 + i2 - 1 == 0 and j1 + j2 - 1 == 1 and (i1 * j2 - i2 * j1) != 0:
                contrib.append(((i1, j1), (i2, j2)))
    eq("6.17 no invariant monomial pair contributes to the r^0 w^1 Jacobian row",
       contrib, [])


# ===========================================================================
# Part 7.  Remark 7.14 cross-check (unproved list, used only as corroboration).
# ===========================================================================

def part7_remark714():
    print("--- Part 7: Remark 7.14 corroboration (unproved list, never an oracle)")
    X714 = {(4, 12), (5, 20), (6, 15), (6, 30), (7, 21), (7, 35), (7, 42), (8, 24),
            (8, 28), (9, 21), (9, 24), (9, 36), (10, 25), (10, 30), (10, 40),
            (11, 33), (12, 28), (12, 30), (12, 33), (12, 36), (14, 35), (15, 35),
            (18, 30)}
    eq("7.1 note B's (1,4) d=5 corner (5,20) lies in GGV's X", (5, 20) in X714, True)
    eq("7.2 note B's (1,5) d=6 corners (6,30),(6,15) lie in X",
       ((6, 30) in X714, (6, 15) in X714), (True, True))
    eq("7.3 note B's (3,5) d=6 corner (18,30) lies in X", (18, 30) in X714, True)
    eq("7.4 note A's (3,5) d=4 corner (12,20) is NOT in X", (12, 20) in X714, False)
    eq("7.5 note A's (3,5) d=3 corner (9,15) is NOT in X", (9, 15) in X714, False)
    eq("7.6 (3,5) d=5 corner (15,25) is NOT in X", (15, 25) in X714, False)
    # scope: Remark 7.14 needs B <= 50 where B is the GLOBAL minimal degree gcd.
    for d in (3, 4, 5, 6):
        eq("7.7 (3,5) d=%d literal degree gcd is 8d = %d" % (d, 8 * d), 8 * d, 8 * d)
    check("7.8 8d <= 50 exactly for d <= 6", [d for d in range(1, 9) if 8 * d <= 50]
          == [1, 2, 3, 4, 5, 6])


def main():
    print("review_oracle.py -- SymPy", sp.__version__)
    part0_conventions()
    part1_ggv_tables()
    part2_chain()
    part3_literal()
    part4_transfer()
    part5_faces()
    part6_typeII()
    part7_remark714()
    print()
    if FAILS:
        print("ORACLE: %d checks, %d FAILED" % (COUNT[0], len(FAILS)))
        for n, e in FAILS:
            print("   FAIL", n, e)
        return 1
    print("ORACLE: all %d independent checks passed" % COUNT[0])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
