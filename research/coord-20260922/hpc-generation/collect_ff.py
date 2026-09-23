# collect_ff.py CAMPAIGN [...] -- compact summary of the FF campaign ($RUNS/<campaign>/res/*.jsonl; run on a
# cluster): status counts; per family: curves, G = Z, scanned, nonabelian-certified, index reached, max D under
# the node rule; every FLAG (GAP) and every replay-CONFIRMED counterexample seed (node rule and D >= 1).
import sys, os, json, glob
from collections import Counter, defaultdict
recs = {}
for camp in sys.argv[1:]:
    for f in glob.glob(os.path.join(os.environ["RUNS"], camp, "res", "*.jsonl")):
        for l in open(f):
            try: r = json.loads(l)
            except Exception: continue
            recs[(camp, r["cid"])] = r
st = Counter(r.get("status", "?").split()[0] for r in recs.values())
print(f"records {len(recs)}; status {dict(st)}")
fam = defaultdict(Counter); idx = Counter(); maxd = Counter()
for r in recs.values():
    F = fam[r.get("family", "?").split(":")[0]]; F["curves"] += 1
    F["G=Z"] += r.get("status") == "G-cyclic"; F["scanned"] += r.get("status") == "scanned"
    F["nonab"] += bool(r.get("nonabelian")); F["in_class"] += bool(r.get("in_class"))
    if r.get("status") == "scanned":
        idx[r.get("max_index_complete")] += 1; maxd[r.get("maxD_star")] += 1
        F["idx>=12"] += (r.get("max_index_complete") or 0) >= 12
print("family       curves   G=Z scanned nonab-cert idx>=12 in-class")
for k in sorted(fam):
    F = fam[k]; print(f"{k:12s} {F['curves']:6d} {F['G=Z']:5d} {F['scanned']:7d} {F['nonab']:10d} {F['idx>=12']:7d} {F['in_class']:8d}")
print("scanned curves by max complete index:", dict(sorted(idx.items(), key=lambda kv: kv[0] or 0)))
print("scanned curves by max D under (*) (-99 = no (*)-action):", dict(maxd))
types = Counter((r["n"], r["s"]) for r in recs.values() if r.get("nonabelian"))
print(f"nonabelian-certified curves over {len(types)} types; top: {types.most_common(8)}")
fl = [r for r in recs.values() if r.get("flags")]
conf = [r for r in fl if any(f["replay"].get("ok") and f["replay"].get("star") and f["replay"].get("D", 0) >= 1 for f in r["flags"])]
print(f"GAP flags on {len(fl)} curves; REPLAY-CONFIRMED counterexample seeds (node rule, D >= 1): {len(conf)}")
for r in conf[:10]:
    h = [f["replay"] for f in r["flags"] if f["replay"].get("D", 0) >= 1][0]
    print(f"  !!! cid {r['cid']} {r['family']} ({r['n']},{r['s']}) in_class={r.get('in_class')} {h} p={r['pc']} q={r['qc']}")
