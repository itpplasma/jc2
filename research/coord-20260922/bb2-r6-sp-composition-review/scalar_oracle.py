"""Independent brute-force oracle for the scalar content of 01 s.2 (I=1).
Enumerates actual-source scalar data, not permutations; no code shared with
check_slack_one.py or check_46_i1.py. Inputs (1)-(3) of 01 s.1 as quoted there.
A configuration: missing primes (a_j,f_j) with sum a_j f_j=e, one mult-2 branch
with L* in [0,J], global mu-1=e+J-L*, the cusp placed alone or with k smooth
branches, and at least one multibranch point (N>=1). Report every survivor."""
from itertools import combinations_with_replacement as cwr

def partitions(e):  # multisets of (a,f) with sum a*f = e
    pairs = [(a, f) for a in range(1, e + 1) for f in range(1, e + 1) if a * f <= e]
    out = []
    def rec(rem, start, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for i in range(start, len(pairs)):
            a, f = pairs[i]
            if a * f <= rem:
                rec(rem - a * f, i, cur + [(a, f)])
    rec(e, 0, []); return out

surv, bad = [], []
for mu in range(2, 25):
    for e in range(1, mu):
        for P in partitions(e):
            J = sum((a - 1) * f for a, f in P); c = sum(f for a, f in P)
            assert c == e - J
            for Ls in range(0, J + 1):
                if mu - 1 != e + J - Ls: continue
                D = J - Ls  # cusp defect (mult-1)J - L*
                # cusp point with k extra smooth branches: n = mu-(k+1)e-D
                cusp_ok = {k: mu - (k + 1) * e - D >= 0 for k in range(0, 4)}
                # pure smooth multibranch point with b>=2 branches: n = mu - b e
                smooth_ok = {b: mu - b * e >= 0 for b in range(2, 5)}
                # N>=1: either cusp shares (k>=1) or a smooth b>=2 point exists
                for k in range(0, 4):
                    if not cusp_ok[k]: continue
                    Nok = k >= 1 or any(smooth_ok.values())
                    if not Nok: continue
                    rec = (mu, e, P, J, c, Ls, k,
                           [b for b in smooth_ok if smooth_ok[b]], mu - e - D)
                    surv.append(rec)
                    if not (k == 0 and mu == 2 * e and J == e - 1 and c == 1 and Ls == 0
                            and smooth_ok[2] and not smooth_ok[3] and mu - e - D == 1):
                        bad.append(rec)
print("survivors:", len(surv), " violating 01-(5)/(6):", len(bad))
print("survivors with e=1 (killed only by the topological e>=2 step):",
      [r[:3] for r in surv if r[1] == 1])
ok = [r for r in surv if r[1] >= 2]
print("e>=2 survivors all have one prime (a,f)=(e,1):",
      all(r[2] == ((r[1], 1),) for r in ok), " count", len(ok))
print("sample:", ok[:3])
print("violators:", bad, " all have e=1:", all(r[1] == 1 for r in bad))
