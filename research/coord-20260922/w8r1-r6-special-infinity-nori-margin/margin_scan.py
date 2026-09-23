"""Scan of all two-pair ends at infinity with d<=DMAX.
End data: d=m's, a=m'r (r<s coprime, m'>=2), delta2 in <r,s>, 1<=delta2<m'rs,
gcd(delta2,m')=1 (Abhyankar-Moh conditions).  k2 = delta2-(s-1)a.
FORMULA: M = d+k2-1 = d-1+delta2-(s-1)a ; Ctilde_inf^2 = m'*delta2.
BLOWUP: germ w=sigma^d, u=sigma^(d-a)+sigma^(d-k2); boundary L={w=0}."""
import sys, math, time
from blowup import blowup, blowup_fast, series_from_exps
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
MODE = sys.argv[2] if len(sys.argv) > 2 else "all"   # "all" or "formula"
def semigroup(r, s, N):
    S = [False] * (N + 1)
    for i in range(0, N // r + 1):
        for j in range(0, (N - i * r) // s + 1):
            S[i * r + j * s] = True
    return S
rows = []; bad = 0; nonpos = []; t0 = time.time()
for s in range(2, DMAX + 1):
    for r in range(1, s):
        if math.gcd(r, s) != 1: continue
        for mp in range(2, DMAX // s + 1):
            d, a = mp * s, mp * r
            S = semigroup(r, s, mp * r * s)
            for D2 in range(1, mp * r * s):
                if not S[D2] or math.gcd(D2, mp) != 1: continue
                k2 = D2 - (s - 1) * a
                M = d + k2 - 1
                C2 = mp * D2
                dfin2 = (s - 1) * a + (mp - 1) * D2 - d + 1   # 2*delta_fin (conductor)
                assert M + dfin2 == C2
                rec = (d, a, mp, r, s, D2, k2, M, dfin2 // 2)
                if MODE == "all":
                    g = d - k2
                    N = 2 * g + 2 * d + 20
                    x = series_from_exps([(d - a, 1), (g, 1)], N)   # u
                    y = series_from_exps([(d, 1)], N)                # w
                    try:
                        ms = blowup_fast(x, y, False, True)
                        if d <= 10:
                            assert blowup(x.copy(), y.copy(), False, True) == ms
                        if D2 % 97 == 1:  # precision-stability subsample
                            N2 = 2 * N
                            assert blowup_fast(series_from_exps([(d - a, 1), (g, 1)], N2), series_from_exps([(d, 1)], N2), False, True) == ms
                    except RuntimeError as e:
                        bad += 1; print('FAIL', rec, e); continue
                    Mb = 3 * d - 2 - sum(ms); C2b = d * d - sum(m * m for m in ms)
                    if Mb != M or C2b != C2:
                        bad += 1; print("MISMATCH", rec, Mb, C2b, ms)
                rows.append(rec)
                if M <= 0: nonpos.append(rec)
print(f"DMAX={DMAX} mode={MODE} ends={len(rows)} mismatches={bad} nonpos={len(nonpos)} time={time.time()-t0:.1f}s")
with open(f"scan_d{DMAX}_{MODE}.tsv", "w") as f:
    f.write("d\ta\tmp\tr\ts\tdelta2\tk2\tM\tdelta_fin\n")
    for rec in rows: f.write("\t".join(map(str, rec)) + "\n")
with open(f"nonpos_d{DMAX}.tsv", "w") as f:
    f.write("d\ta\tmp\tr\ts\tdelta2\tk2\tM\tdelta_fin\n")
    for rec in nonpos: f.write("\t".join(map(str, rec)) + "\n")
for rec in nonpos[:12]: print("M<=0:", rec)
