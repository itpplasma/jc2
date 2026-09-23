"""Mate-less control and general-h remark (reviewer side note, not a claim of the reviewed proof).
E: P alone (no Q, no TD proportionality) with the NQ anchor p_1=2: which z give p_N=16, 18 AND are
   monomially feasible (arc oracle)?  F: data m (TD z=2m,z'=3m) surviving the bound
   pN<=4p3-ceil(p3/5), qN<=4q3-ceil(q3/5) and (Q1), for h<=16 (formula only)."""
from oracle import feasible
for pN in (16, 18):
    ok = []
    for z1 in range(0, 3):
        for z2 in range(0, 5):
            z3 = pN - 6 - 7*z1 - 4*z2
            if z3 >= 0 and feasible(2+2*z1+z2, pN):
                ok.append((z1, z2, z3))
    print(f"E: mate-less P, p_N={pN}: feasible z = {ok}")
cl = lambda x: -(-x//5)
for h in range(7, 17):
    surv = []
    for m1 in range(0, h):
        for m2 in range(0, h):
            m3 = h - 3 - 7*m1 - 4*m2
            if m3 < 0: continue
            p3, q3 = 2+4*m1+2*m2, 3+6*m1+3*m2
            if (p3 >= 5 or q3 >= 5) and 2*h <= 4*p3-cl(p3) and 3*h <= 4*q3-cl(q3):
                surv.append((m1, m2, m3))
    print(f"F: h={h} survivors {surv}")
