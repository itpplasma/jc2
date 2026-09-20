#!/usr/bin/env python3
"""Passport enumeration against the generation bound  r*sum_i m'_i*kappa_i >= mu-1.

Reduced passport (mu; r; [(m'_i, m_i, F_i)]_{i=1..k}) where
    m'_i  = Chau multiplier of h_i          (deg_P h_i = m'_i r),
    m_i   = sum_{j over i} e_j f_j          (missing weight over h_i),
    F_i   = sum_{j over i} f_j              (number of missing sheets counted
                                             by residue degree),
    kappa_i = sum_j (e_j-1) f_j = m_i - F_i.
The bound depends on the ramification multiset {(e_j,f_j)} over h_i ONLY through
(m_i, F_i); R1 below checks that every (m,F) with 1 <= F <= m is realizable and
counts how many multisets sit in each class.

Constraints imposed:
  (E2)  sum_i m_i <= mu - 1   [R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY, scope:
        E_j disjoint smooth affine lines, h_i^nu = A^1]
  d_i = mu - m_i >= 1 (implied by (E2) for k>=1)
  F_i >= 1 (every h_i carries at least one missing divisor -- it is nonproper)
  ranges: 2 <= mu <= 14, 1 <= r <= 3, 1 <= k <= 3, 1 <= m'_i <= 4.
  Heitmann gcd(deg P, deg Q) >= 16 constrains only K in deg P = K r,
  deg Q = K s; it involves NO enumeration variable, so it removes nothing here.
  Recorded explicitly; see R1H below.
"""
import sys, itertools
from collections import defaultdict

MU_MAX, R_MAX, K_MAX, MP_MAX = 14, 3, 3, 4
OUT = "P-INV-A-topology-2-exclusions.tsv"

def ram_multisets(m):
    """All multisets of pairs (e,f), e>=1, f>=1, with sum e*f = m (m>=1)."""
    res = []
    pairs = [(e, f) for e in range(1, m+1) for f in range(1, m//e+1)]
    pairs.sort()
    def rec(idx, rest, cur):
        if rest == 0:
            res.append(tuple(cur)); return
        for t in range(idx, len(pairs)):
            e, f = pairs[t]
            if e*f > rest: continue
            cur.append((e, f)); rec(t, rest-e*f, cur); cur.pop()
    rec(0, m, [])
    return res

def main():
    # ---- R1: which (m,F) classes are realizable, with multiplicities ----
    print("[R1] realizability of (m,F) by a multiset {(e_j,f_j)}: m<=13")
    cls = defaultdict(int); tot = 0
    for m in range(1, 14):
        for ms in ram_multisets(m):
            F = sum(f for e, f in ms)
            cls[(m, F)] += 1; tot += 1
    ok = all((m, F) in cls for m in range(1, 14) for F in range(1, m+1))
    extra = [k for k in cls if not (1 <= k[1] <= k[0])]
    print("     total ramification multisets with m<=13:", tot)
    print("     every (m,F) with 1<=F<=m realized:", ok, "| classes outside that range:", extra)
    print("     multiplicity examples: (m,F)->#multisets",
          {k: cls[k] for k in [(1,1),(4,1),(4,2),(6,1),(6,3),(12,1),(13,1)]})
    print("[R1H] Heitmann HEIT90-T223 (gcd(deg P,deg Q)>=16) involves K, not any of")
    print("      mu, r, k, m'_i, m_i, F_i: it cuts NOTHING from this enumeration.")

    # ---- component data ----
    comps = []          # (m, m', F) sorted by m for pruning
    for m in range(1, MU_MAX):
        for mp in range(1, MP_MAX+1):
            for F in range(1, m+1):
                comps.append((m, mp, F))
    comps.sort()
    n = len(comps)
    print("[R2] component data triples (m,m',F) with m<=%d: %d" % (MU_MAX-1, n))

    # ---- enumerate sorted multisets of <=K_MAX components with sum m <= MU_MAX-1 ----
    multisets = []
    for i in range(n):
        mi = comps[i][0]
        if mi > MU_MAX-1: break
        multisets.append((comps[i],))
        for j in range(i, n):
            mj = comps[j][0]
            if mi+mj > MU_MAX-1: break
            multisets.append((comps[i], comps[j]))
            for l in range(j, n):
                ml = comps[l][0]
                if mi+mj+ml > MU_MAX-1: break
                multisets.append((comps[i], comps[j], comps[l]))
    print("[R2] sorted component multisets (k<=3, sum m <= %d): %d" % (MU_MAX-1, len(multisets)))

    # ---- main loop ----
    tot_adm = 0; tot_viol = 0
    per = defaultdict(lambda: [0, 0])          # (mu,r,k) -> [admissible, violating]
    surv_min_summ = {}                          # (mu,r) -> min sum m over survivors
    surv_minmaxmp = {}                          # (mu,r) -> min over survivors of max m'_i
    cor_r1 = [0, 0]                             # (r=1, all m'=1): [count, violating]
    fh = open(OUT, "w")
    fh.write("mu\tr\tk\tpassport[(m',m,F)]\tkappa_i\tTheta=sum m'_i kappa_i\tr*Theta\tmu-1\n")
    for ms in multisets:
        k = len(ms); summ = sum(c[0] for c in ms)
        Theta = sum(c[1]*(c[0]-c[2]) for c in ms)
        for mu in range(summ+1, MU_MAX+1):
            if mu < 2: continue
            for r in range(1, R_MAX+1):
                tot_adm += 1; per[(mu, r, k)][0] += 1
                bad = (r*Theta < mu-1)
                if all(c[1] == 1 for c in ms) and r == 1:
                    cor_r1[0] += 1; cor_r1[1] += 1 if bad else 0
                if bad:
                    tot_viol += 1; per[(mu, r, k)][1] += 1
                    pp = ",".join("(%d,%d,%d)" % (c[1], c[0], c[2]) for c in ms)
                    kp = ",".join(str(c[0]-c[2]) for c in ms)
                    fh.write("%d\t%d\t%d\t%s\t%s\t%d\t%d\t%d\n" % (mu, r, k, pp, kp, Theta, r*Theta, mu-1))
                else:
                    key = (mu, r)
                    if key not in surv_min_summ or summ < surv_min_summ[key]:
                        surv_min_summ[key] = summ
                    mx = max(c[1] for c in ms)
                    if key not in surv_minmaxmp or mx < surv_minmaxmp[key]:
                        surv_minmaxmp[key] = mx
    fh.close()
    print("[R3] admissible reduced passports (E2 + ranges):", tot_adm)
    print("[R3] VIOLATING the bound (= new exclusion set)  :", tot_viol,
          "(%.1f%%)" % (100.0*tot_viol/tot_adm))
    print("[R3] surviving                                  :", tot_adm-tot_viol)
    print("[R3] full exclusion list written to", OUT)

    # ---- Corollary A: r = 1 and all m'_i = 1 ----
    print("[R4] Corollary A (r=1, all m'_i=1): passports %d, violating %d -> %s"
          % (cor_r1[0], cor_r1[1], "ALL EXCLUDED" if cor_r1[0] == cor_r1[1] else "NOT ALL"))

    # ---- Corollary B: strata in which EVERY admissible passport is excluded ----
    full = sorted([key for key in {(a, b) for (a, b, c) in per}
                   if all(per[(key[0], key[1], kk)][0] == per[(key[0], key[1], kk)][1]
                          for kk in range(1, K_MAX+1) if per[(key[0], key[1], kk)][0] > 0)])
    print("[R5] (mu,r) strata with NO survivor at all:", full)

    # ---- table ----
    print("[R6] per-(mu,r) table: admissible / excluded / surviving"
          " | min sum m_i among survivors | min max m'_i among survivors")
    for mu in range(2, MU_MAX+1):
        for r in range(1, R_MAX+1):
            a = sum(per[(mu, r, kk)][0] for kk in range(1, K_MAX+1))
            v = sum(per[(mu, r, kk)][1] for kk in range(1, K_MAX+1))
            if a == 0: continue
            print("     mu=%2d r=%d : %7d / %7d / %7d | %s | %s"
                  % (mu, r, a, v, a-v,
                     surv_min_summ.get((mu, r), "-"), surv_minmaxmp.get((mu, r), "-")))

if __name__ == "__main__":
    main()
