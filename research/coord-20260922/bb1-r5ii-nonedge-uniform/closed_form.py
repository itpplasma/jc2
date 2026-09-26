"""bb1: closed-form families F1 (|x|=1), F2 (|x|=2) for R5(ii) hM=1, t<=1, D>=2.
Path A (closed form, this file): loop over (g, A, r) only; e, D, s, mu are formulas.
Path B (independent): re-execute w9r2's brute-force check_lens_match.py (loops over r,s,|x|,A,g)
and take its final list `fin`. Compare sets on w9r2's window A<=7, 2<=g<=8, 2<=r<s<60.
Also: an exhaustive brute force of the raw constraints (E1, E2, RH, cone divisibility, Lemma C, B3,
oriented lens, mu>=2e) on a LARGER window (g<=30, A<=12, s<200, |x|<=60) with no family ansatz,
to test the claim that every survivor has e=g+|x| and |x| in {1,2}."""
import runpy, io, contextlib, sys
from math import gcd

def fam(gmax, Amax, smax):
    out = set()
    for g in range(2, gmax+1):
        for A in range(1, Amax+1):
            for ax in (1, 2):
                if (g*A-1) % ax: continue
                D = (g*A-1)//ax
                if D < 2: continue
                e = g + ax
                if gcd(g, e) != 1: continue
                num = e*A + 1
                if num % ax: continue
                S = num//ax                      # r+s from RH
                for r in range(2, S):
                    s = S - r
                    if not (r < s < smax) or gcd(r, s) != 1: continue
                    if A > 1 and r % A and s % A: continue
                    mu = r*s*ax//A
                    if mu < 2*e: continue
                    out.add((A, g, D, ax, r, s, e, mu))
    return out

# Path B
buf = io.StringIO()
src = open("research/coord-20260922/w9r2-r5-hm1-exceptional-fibre-lens/check_lens_match.py").read()
ns = {"__name__": "w9r2"}
with contextlib.redirect_stdout(buf):
    try:
        exec(compile(src, "check_lens_match.py", "exec"), ns)
    except SystemExit:
        pass
fin = set(ns["fin"])
FA = fam(8, 7, 60)
print("w9r2 fin:", len(fin), " closed form:", len(FA), " equal:", fin == FA)
edge = sorted(z for z in FA if z[7] == 2*z[6])
print("edge in window:", edge)
nonedge = FA - set(edge)
print("non-edge in window:", len(nonedge), " by |x|:", {k: sum(1 for z in nonedge if z[3]==k) for k in (1,2)})
# identity A(mu-2e) = |x|((r-2)(s-2)-4)+2
print("identity holds:", all(z[0]*(z[7]-2*z[6]) == z[3]*((z[4]-2)*(z[5]-2)-4)+2 for z in FA))

# Path C: raw brute force, larger window, no ansatz on e or |x|
raw = set()
GM, AM, SM, XM = 30, 12, 200, 60
for r in range(2, SM):
    for s in range(r+1, SM):
        if gcd(r, s) != 1: continue
        for ax in range(1, XM+1):
            N = ax*(r+s) - 1
            for A in range(1, AM+1):
                if N % A: continue
                if A > 1 and r % A and s % A: continue
                e = N//A
                if (r*s*ax) % A: continue
                mu = r*s*ax//A
                if not (1 <= e <= mu): continue
                for g in range(2, GM+1):
                    if (g*A-1) % ax: continue
                    D = (g*A-1)//ax
                    if D < 2: continue
                    if e > g + ax: continue                      # Lemma C
                    if gcd(g, e) != 1 or g > e-1: continue       # B3
                    if (e - ax) % g: continue                    # oriented lens e = |x| mod g
                    if mu < 2*e: continue                        # Sigma + NODE_FREE
                    raw.add((A, g, D, ax, r, s, e, mu))
FC = fam(GM, AM, SM)
print("raw big window:", len(raw), " closed form big window:", len(FC), " equal:", raw == FC)
print("raw: all e=g+|x|:", all(z[6]==z[1]+z[3] for z in raw), " |x| values:", sorted({z[3] for z in raw}))
print("first non-edge survivors by mu:", sorted((z for z in raw if z[7] > 2*z[6]), key=lambda z:(z[7],z))[:6])
