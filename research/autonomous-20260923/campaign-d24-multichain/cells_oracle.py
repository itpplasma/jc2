#!/usr/bin/env python3
"""Replay the bn1 table transcription against the pinned printed extraction."""
import re, sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "research/coord-20260922/bm2-r8c-b2-d10-corner-transfer/"

# Engine A: hand transcription of every ratio-2:3 row of [ALG], section 6.
A = [((5,20),"F2",(2,3),75),((5,20),"F3",(3,2),75),((7,21),"F9",(2,3),84),
     ((9,24),"F17",(2,3),99),((8,24),"F22*",(2,3),96),
     ((7,35),"(19/7,5)",(2,3),126),((7,42),"(13/7,6)",(3,2),147),((7,42),"(13/7,6)",(2,3),147),
     ((8,28),"(11/4,7)",(3,2),108),((9,36),"(17/9,4)",(3,2),135),((9,36),"(17/9,4)",(2,3),135),
     ((11,33),"(19/4,8)",(2,3),132),((12,33),"(11/3,8)",(2,3),135),
     ((8,32),"(8,28)(11/4,7)",(3,2),120),((8,40),"(8,28)(11/4,7)",(3,2),144),
     ((9,27),"(9,24)(11/3,8)",(2,3),108),((9,36),"(9,24)(11/3,8)",(2,3),135),
     ((10,40),"(16/5,6)(23/10,3)",(3,2),150),((10,40),"(18/5,8)(8/5,3)",(3,2),150),
     ((12,30),"(16/3,10)(11/6,3)",(3,2),126),((12,36),"(12,33)(11/3,8)",(2,3),144),
     ((12,36),"(9,24)(11/3,8)",(2,3),144),((12,36),"(21/4,9)(19/4,8)",(2,3),144),
     ((12,36),"(21/4,9)(12/4,5)",(2,3),144),((12,36),"(12,30)(16/3,10)(11/6,3)",(3,2),144)]

def engine_b():
    fam = {}
    for ln in open(SRC / "alg-sec5-pp24-25.txt"):
        m = re.match(r"\s*(F\d+)\s+\((\d+),\s*(\d+)\)", ln)
        if m: fam[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    rows = []
    for ln in open(SRC / "alg-sec6-pp26-29.txt"):
        m = re.match(r"\s*(F\d+)\s+\((\d),(\d)\)\*?\s+(\d+)\s*$", ln)
        if m:
            rows.append((fam[m.group(1)], (int(m.group(2)), int(m.group(3))), int(m.group(4))))
            continue
        m = re.match(r"\s*\((\d+),(\d+)\)\s+(.*?)\s+\((\d),(\d)\)\s+(\d+)\s*$", ln)
        if m:
            rows.append(((int(m.group(1)), int(m.group(2))),
                         (int(m.group(4)), int(m.group(5))), int(m.group(6))))
    return [r for r in rows if sorted(r[1]) == [2, 3]]

def transport(a, b, g, G):
    out = []
    for M in range(1, 60):
        for N in range(1, 60):
            if a*M + b*N != G: continue
            if g >= a+b: out.append((M, N, "p,q>0 possible"))
            if g == a: out.append((M, N, "(p,q)=(1,0)"))
            if g == b: out.append((M, N, "(p,q)=(0,1)"))
    return out

def superset(a, b, g, G):
    return [(M,N,p,q) for M in range(1,60) for N in range(1,60) if a*M+b*N == G
            for p in range(M+1) for q in range(N+1)
            if (p,q)!=(0,0) and a*p+b*q == g]

def run(d):
    g = d//2
    Gmax = 4*g+1
    rows_a = sorted({(a0,mn,deg) for (a0,_,mn,deg) in A if sorted(mn)==[2,3]})
    rows_b = sorted(set(engine_b()))
    assert rows_a == rows_b, ("transcription mismatch", set(rows_a)^set(rows_b))
    for (a,b),mn,deg in rows_a:
        assert deg == max(mn)*(a+b), ((a,b),mn,deg)
    print(f"d={d} g={g} G in [16,{Gmax}]; printed table transcriptions agree ({len(rows_a)} rows)")
    survivors = set()
    for (a,b) in sorted({r[0] for r in rows_a}):
        for G in range(16,Gmax+1):
            exact = transport(a,b,g,G)
            sup = superset(a,b,g,G)
            if bool(exact) != bool(sup):
                print(f"  SUPerset only: G={G} A0={(a,b)} witnesses={sup}")
            if exact:
                survivors.add((G,(a,b)))
                print(f"  survivor G={G} A0={(a,b)} transport={exact} superset={sup}")
    for G in range(max(16,2*d-2), min(Gmax,2*d+1)+1):
        A0 = (d//2,G-d//2)
        listed = A0 in {r[0] for r in rows_a}
        print(f"  standard-corner G={G}: A0={A0} {'LISTED' if listed else 'absent'}"
              + (" [outside 150 degree cap]" if 3*G>150 else ""))
    for G,A0 in sorted(survivors):
        for x,ch,mn,deg in A:
            if x == A0:
                print(f"  cell G={G} A0={A0} chain={ch} (m,n)={mn} maxdeg={deg}")

if __name__ == "__main__":
    for d in map(int, sys.argv[1:] or ["22", "24"]): run(d)
