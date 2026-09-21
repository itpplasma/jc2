#!/usr/bin/env python3
# artin_vs_sage.py NAME_bm.json -- independent check of artin.py's right Artin action against Sage's FreeGroup action
# (g * braid, libgap) on every braid of the factorisation (each generator), on every prefix of every braid,
# and on random braids.  Run with the system python3 (Sage is importable there).
import sys, json, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artin import act
from sage.all import BraidGroup, FreeGroup
bm = json.load(open(sys.argv[1])); n = bm['n']; B = BraidGroup(n); FG = FreeGroup(n); g = FG.gens()
def tz(w): return [int(a) for a in w.Tietze()]
print("Sage convention: g1*s1 =", g[0]*B([1]), "; g2*s1 =", g[1]*B([1]), " | artin.py:", act(n,[1],[1]), act(n,[2],[1]), flush=True)
ok = True; t0 = time.time(); cnt = 0
for i, b in enumerate(bm['braids']):
    bb = B(b)
    for j in range(n):
        cnt += 1; t1 = time.time(); sg = tz(g[j] * bb); ap = act(n, [j + 1], b)
        if sg != ap: ok = False
        print(f"   braid {i+1} (|beta|={len(b)}) g_{j+1}: Sage {time.time()-t1:.2f}s, |image|={len(sg)}, agrees with artin.py: {sg == ap}", flush=True)
    for L in range(1, len(b)):            # every proper prefix: checks the letter-by-letter composition
        bb = B(b[:L])
        for j in range(n):
            cnt += 1
            if tz(g[j] * bb) != act(n, [j + 1], b[:L]): ok = False; print("MISMATCH braid", i + 1, "prefix", L, "gen", j + 1, flush=True)
    print(f"   braid {i+1}: all {len(b)-1} proper prefixes x {n} generators checked, agree so far: {ok} ({time.time()-t0:.1f}s)", flush=True)
random.seed(7)
for _ in range(100):
    b = [random.choice([k for k in range(-(n-1), n) if k != 0]) for _ in range(random.randint(1, 10))]
    for j in range(n):
        cnt += 1
        if tz(g[j] * B(b)) != act(n, [j + 1], b): ok = False; print("MISMATCH random", b, j + 1, flush=True)
print(f"ARTIN ACTION artin.py == Sage FreeGroup action on {cnt} (braid word, generator) pairs: {ok}  ({time.time()-t0:.1f}s)", flush=True)
