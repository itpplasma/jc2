#!/usr/bin/env python3
"""d=24 (and d=26 scope) cell list for the exact common TD/T chart.
Engine A: hand transcription of every ratio-2:3 row of [ALG]=arXiv:1708.07936v1 sec.6.
Engine B: automatic parse of the pinned text extraction of sec.5/sec.6 (bm2 packet).
Transport (reviewed, gghv-u-degree-transport-low): G=aM+bN, g=ap+bq, and
  g>=a+b if p,q>0; g=a if (p,q)=(1,0); g=b if (p,q)=(0,1).
Oracle for the arithmetic: brute force over (M,N,p,q) WITHOUT the three alternatives
(only 0<=p<=M, 0<=q<=N, (p,q)!=(0,0)), a superset; differences are printed as NOTE lines.
Standard-corner filter (row8c-d22-corner-low, IPWS): 2d-2<=G<=2d+1 => A0=(d/2,G-d/2)."""
import re, sys
from fractions import Fraction as Fr
SRC = "/home/ert/proj/jc2/research/coord-20260922/bm2-r8c-b2-d10-corner-transfer/"
# Engine A: (A0, chain after A0, printed (m,n), printed maxdeg)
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
def engineB():
    fam = {}
    for ln in open(SRC+"alg-sec5-pp24-25.txt"):
        m = re.match(r"\s*(F\d+)\s+\((\d+),\s*(\d+)\)", ln)
        if m: fam[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    rows = []
    for ln in open(SRC+"alg-sec6-pp26-29.txt"):
        m = re.match(r"\s*(F\d+)\s+\((\d),(\d)\)\*?\s+(\d+)\s*$", ln)
        if m:
            rows.append((fam[m.group(1)], (int(m.group(2)),int(m.group(3))), int(m.group(4)))); continue
        m = re.match(r"\s*\((\d+),(\d+)\)\s+(.*?)\s+\((\d),(\d)\)\s+(\d+)\s*$", ln)
        if m:
            rows.append(((int(m.group(1)),int(m.group(2))),(int(m.group(4)),int(m.group(5))),int(m.group(6))))
    return [r for r in rows if sorted(r[1]) == [2,3]]
def transport_ok(a,b,g,G):
    out=[]
    for M in range(1,60):
        for N in range(1,60):
            if a*M+b*N!=G: continue
            if g>=a+b: out.append((M,N,"p,q>0 possible"))
            if g==a: out.append((M,N,"(p,q)=(1,0)"))
            if g==b: out.append((M,N,"(p,q)=(0,1)"))
    return out
def brute(a,b,g,G):
    return [(M,N,p,q) for M in range(1,60) for N in range(1,60) if a*M+b*N==G
            for p in range(M+1) for q in range(N+1) if (p,q)!=(0,0) and a*p+b*q==g]
def run(d):
    g=d//2; Gmax=4*g+1
    rA=sorted({(a0,mn,deg) for (a0,_,mn,deg) in A if sorted(mn)==[2,3]})
    rB=sorted(set(engineB()))
    assert rA==rB, ("engine mismatch", set(rA)^set(rB))
    for (a,b),mn,deg in rA: assert deg==max(mn)*(a+b), (a,b,mn,deg)
    covered=max(deg//3 for _,_,deg in rA)  # table scope: 3*G0<=150
    print(f"d={d} g={g} G in [16,{Gmax}]  table scope G0<={150//3} (rows up to {covered})")
    surv=set()
    for (a,b) in sorted({r[0] for r in rA}):
        for G in range(16,Gmax+1):
            t=transport_ok(a,b,g,G); br=brute(a,b,g,G)
            if bool(t)!=bool(br):
                print(f"  NOTE superset-only G={G} A0={(a,b)} brute={br} (removed by the transport's zero-weight Jacobian clause)")
            if t: surv.add((G,(a,b))); print(f"  survivor G={G} A0={(a,b)} {t} brute={br}")
    for G in range(max(16,2*d-2),min(Gmax,2*d+1)+1):
        A0=(d//2,G-d//2); ok=A0 in {r[0] for r in rA}
        print(f"  corner filter G={G}: A0={A0} {'LISTED' if ok else 'absent'}"
              + ("" if 3*G<=150 else "  [OUTSIDE table scope 3G>150]"))
    unscoped=[G for G in range(16,Gmax+1) if 3*G>150]
    print(f"  G with 3G>150 (outside [ALG] scope): {unscoped}")
    for G,a0 in sorted(surv):
        for (x,ch,mn,deg) in A:
            if x==a0: print(f"    cell G={G} A0={a0} chain {ch} printed (m,n)={mn} maxdeg={deg}")
    return surv
if __name__=="__main__":
    for d in map(int,sys.argv[1:] or ["22","24","26"]): run(d)
