# collect.py CAMPAIGN [CAMPAIGN ...] -- compact summary of $RUNS/<campaign>/res/*.jsonl (run on the cluster):
# status counts, per family: curves with a complete walk, EXISTS-CLEAN under rule A / rule B, chambers, dirty
# fraction, the lowest clean fractions, and every FLAG (complete walk without a clean chamber).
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
fam = defaultdict(lambda: Counter())
lowest = []
for r in recs.values():
    if r.get("status") not in ("complete", "partial"): continue
    F = fam[r["family"]]; F["curves"] += 1; F[r["status"]] += 1
    F["generic"] += bool(r.get("generic")); F["chambers"] += r.get("chambers", 0); F["reached"] += r.get("reached", 0)
    F["cleanA_ch"] += r.get("cleanA", 0); F["existsA"] += r.get("cleanA", 0) > 0; F["existsB"] += r.get("cleanB", 0) > 0
    F["dirtyA_unb"] += r.get("dirtyA_unbounded", 0) or 0; F["incons"] += r.get("inconsistent", 0) or 0
    F["short"] += (r.get("short_edges", 0) or 0) > 0
    if r.get("reached"): lowest.append((r.get("cleanA", 0) / r["reached"], r["family"], r["n"], r["s"], r["cid"], r.get("cleanA"), r["reached"]))
print("family   curves complete partial generic existsA existsB  chambers  clean%A dirtyA-unbounded incons short-edge-curves")
for k in sorted(fam):
    F = fam[k]
    print(f"{k:8s} {F['curves']:6d} {F['complete']:8d} {F['partial']:7d} {F['generic']:7d} {F['existsA']:7d} {F['existsB']:7d} "
          f"{F['chambers']:9d} {100 * F['cleanA_ch'] / max(F['reached'], 1):7.2f} {F['dirtyA_unb']:16d} {F['incons']:6d} {F['short']:6d}")
lowest.sort()
print("lowest rule-A clean fractions (frac, family, n, s, cid, clean, reached):")
for x in lowest[:8]: print("  ", tuple(round(v, 4) if isinstance(v, float) else v for v in x))
types = Counter((r["n"], r["s"]) for r in recs.values() if r.get("status") == "complete" and r.get("nofold"))
print(f"no-fold complete curves over {len(types)} types (n,s); smallest counts: {sorted(types.items(), key=lambda kv: kv[1])[:6]}")
flags = [r for r in recs.values() if r.get("status") == "complete" and (r.get("cleanA") == 0 or (r.get("nofold") and r.get("cleanB") == 0))]
print(f"FLAGS (complete walk, no clean chamber): {len(flags)}")
for r in flags[:20]:
    print(f"  !!! cid {r['cid']} {r['family']} ({r['n']},{r['s']}) nofold={r.get('nofold')} cleanA {r.get('cleanA')} cleanB {r.get('cleanB')} "
          f"chambers {r.get('chambers')} p={r['pc']} q={r['qc']}")
