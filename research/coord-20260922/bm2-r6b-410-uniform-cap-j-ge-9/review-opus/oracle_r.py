#!/usr/bin/env python3
"""Reviewer oracle (fresh code path) for the (4,10) I=1 cap/companion system.

Differences from the author's oracles: C_* data come from raw orbifold
Riemann-Hurwitz (not the simplified eq. (1)); the S3 homology filter is a
Smith-normal-form computation of H1 of the filled Seifert piece; companions
come from orbifold Euler characteristic with explicit cone counts (a2,a5),
not from the E-list; the D<=5L/3 bound is NOT imposed (it must follow).
Imported (reviewed) facts: bridge-B constants, H1(filled piece)=Z^t,
companion H1=Z, the ordinary gcd(D,10)=1 obstruction, B=0 => b=v=0,
and (only for N=1) the splice slope h0=j d-((j-1)/2) hC.
"""
import sys
from fractions import Fraction as F
from math import gcd
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ


def h1_free_rank(b, t, cones):
    """H1 of Seifert space: base genus b, t>=1 boundaries, cones (alpha,beta)."""
    # generators: a_1..a_b,b_1..b_b, c_1..c_t, x_1..x_n, h ; relations:
    # alpha x + beta h = 0 per cone; sum c + sum x = 0 (surface rel, abelian)
    n = len(cones)
    ng = 2 * b + t + n + 1
    rows = []
    for i, (al, be) in enumerate(cones):
        r = [0] * ng
        r[2 * b + t + i] = al
        r[-1] = be
        rows.append(r)
    r = [0] * ng
    for i in range(t):
        r[2 * b + i] = 1
    for i in range(n):
        r[2 * b + t + i] = 1
    rows.append(r)
    M = Matrix(rows)
    S = smith_normal_form(M, domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    rank = ng - len(diag)
    torsion = [d for d in diag if d > 1]
    return rank, torsion


def cstar_options(G, k, A):
    """(b,t,v) for C_* after k retained fills; raw RH on annulus+cone(2)."""
    out = []
    deg = G + k
    for b in range(0, 4):
        for t in range(1, 2 * deg + 2):
            for v in range(0, deg + 1):
                if (deg - v) % 2:
                    continue
                raw = 2 - 2 * b - (t + 1 + k) - F(v, 2)
                if raw != F(-deg, 2):
                    continue
                if A == 0:  # fibre filling: bridge B s.5 gives b=0,v=0
                    if b == 0 and v == 0:
                        out.append((b, t, v))
                    continue
                cones = [(2, 1)] * v
                if abs(A) >= 2:
                    cones.append((abs(A), 1))
                rank, tor = h1_free_rank(b, t, cones)
                if rank == t and not tor:
                    out.append((b, t, v))
    return out


def companion_types(maxD):
    """(L,D,n,q,r) with Q filled: genus-0, one boundary, cones a2,a5<=1."""
    res = []
    for n in range(1, maxD + 1):
        for d in range(1, maxD // n + 1):  # base degree q+r
            for r in range(0, d):
                q = d - r
                for a2 in (0, 1):
                    for a5 in (0, 1):
                        if (d - a2) % 2 or (d - a5) % 5:
                            continue
                        lhs = 1 - r - F(a2, 2) - F(4 * a5, 5)
                        if lhs != F(-3 * d, 10):
                            continue
                        D = n * d
                        if r == 0 and gcd(D, 10) != 1:
                            continue  # reviewed ordinary obstruction
                        res.append((n * q, D, n, q, r))
    return sorted(set(res))


def partitions(types, t, sL, sD, start=0):
    if t == 0:
        if sL == 0 and sD == 0:
            yield []
        return
    for i in range(start, len(types)):
        L, D = types[i][0], types[i][1]
        if L <= sL and D <= sD:
            for rest in partitions(types, t - 1, sL - L, sD - D, i):
                yield [types[i]] + rest


def cell(j, e, slope=True, divN=False):
    a = 20 - j
    B = a - 7
    G = gcd(e, abs(B)) if B else e
    N, A = e // G, B // G
    types = companion_types(2 * e)
    surv = []
    for k in range(0, G + 1):
        for (b, t, v) in cstar_options(G, k, A):
            for comps in partitions(types, t, N * (G + k), 2 * e):
                if divN and any(c[0] % N for c in comps):
                    continue
                if slope and N == 1 and any(c[3] != gcd(c[0], j) for c in comps):
                    continue
                surv.append((k, b, t, v, comps))
    return (B, G, N, A), surv


def gaps(gens):
    lim = 200
    S = {0}
    for x in range(1, lim):
        if any(x - g in S for g in gens if x - g >= 0):
            S.add(x)
    return [x for x in range(1, lim) if x not in S]


if __name__ == "__main__":
    print("H1 sanity: solid torus b0 t1 cone2 ->", h1_free_rank(0, 1, [(2, 1)]),
          "; two 2-cones ->", h1_free_rank(0, 1, [(2, 1), (2, 1)]),
          "; b=1 ->", h1_free_rank(1, 1, []))
    for j in range(1, 20, 2):
        g = gaps([4, 10, 20 - j])
        print(f"j={j} gaps<4,10,{20-j}>={len(g)}")
    for j in (9, 11, 13, 15, 17, 19):
        for e in (5, 6):
            c, s = cell(j, e)
            c0, s0 = cell(j, e, slope=False)
            print(f"j={j} e={e} (B,G,N,A)={c} surv(slope-if-N1)={len(s)} surv(no-slope)={len(s0)}")
    for (j, e) in [(1, 9), (1, 5), (1, 7), (5, 5), (5, 6), (7, 5), (7, 6), (5, 8), (3, 5)]:
        c, s = cell(j, e)
        c0, s0 = cell(j, e, slope=False)
        print(f"control j={j} e={e} {c} surv={len(s)} noslope={len(s0)}",
              s[:3] if s else "")
    # uniform G<=2 sweep, no slope used: every odd j<=19, e in 2..12 with gcd(e,|B|)<=2
    bad = []
    for j in range(1, 20, 2):
        for e in range(2, 13):
            B = 13 - j
            G = gcd(e, abs(B)) if B else e
            if G <= 2:
                c, s = cell(j, e, slope=False)
                if s:
                    bad.append((j, e, len(s)))
    print("G<=2 sweep (no slope) cells with survivors:", bad)
