# run_ff.py CAMPAIGN FIRST_CID PER_TASK BUDGET_S -- Slurm array task of the frame-free (FF) campaign: curves
# FIRST + task*PER + k (curves.make3), one JSON line each in $RUNS/CAMPAIGN/res/task_<task>.jsonl (resumable).
# Any replay-confirmed transitive action with the node rule and D >= 1 is written to $RUNS/CAMPAIGN/FLAGS/ and
# printed loudly (counterexample seed; the replay is the second method: original ZvK relators in Python).
import sys, os, json, time, signal, traceback, tempfile
import curves, ffjob

class Timeout(Exception):
    pass

def _alarm(sig, frm):
    raise Timeout()

def main():
    camp, first, per, budget = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    task = int(os.environ.get("SLURM_ARRAY_TASK_ID", sys.argv[5] if len(sys.argv) > 5 else 0))
    base = os.path.join(os.environ["RUNS"], camp)
    for d in ("res", "FLAGS"): os.makedirs(os.path.join(base, d), exist_ok=True)
    out = os.path.join(base, "res", f"task_{task:05d}.jsonl")
    done = set()
    if os.path.exists(out):
        for l in open(out):
            try: done.add(json.loads(l)["cid"])
            except Exception: pass
    wd = tempfile.mkdtemp(prefix=f"ff_{task}_", dir=os.environ.get("TMPDIR", "/tmp"))
    signal.signal(signal.SIGALRM, _alarm)
    for k in range(per):
        cid = first + task * per + k
        if cid in done: continue
        T = time.time(); m = curves.make3(cid)
        if m is None:
            rec = dict(cid=cid, status="gen-failed")
        else:
            signal.alarm(int(budget * 1.3) + 900)
            try:
                rec = ffjob.run_curve(m, budget=budget, workdir=wd)
            except Timeout:
                rec = dict(m, status="timeout")
            except Exception as e:
                rec = dict(m, status=f"error {type(e).__name__} {str(e)[:100]}", tb=traceback.format_exc()[-400:])
            signal.alarm(0)
        rec["wall_s"] = round(time.time() - T, 1); rec["host"] = os.uname().nodename
        rec["job"] = os.environ.get("SLURM_ARRAY_JOB_ID", "local")
        hits = [f for f in rec.get("flags", []) if f["replay"].get("ok") and f["replay"].get("star") and f["replay"].get("D", 0) >= 1]
        if rec.get("flags"):
            json.dump(rec, open(os.path.join(base, "FLAGS", f"cid_{cid}{'_CONFIRMED' if hits else '_gaponly'}.json"), "w"))
        if hits:
            print(f"!!!!! COUNTEREXAMPLE SEED: cid {cid} {rec.get('family')} ({rec.get('n')},{rec.get('s')}) D>=1 with (*), "
                  f"replay-confirmed {len(hits)} action(s): {hits[0]['replay']} !!!!!", flush=True)
        if rec.get("seed") is None: rec.pop("seed", None)
        with open(out, "a") as f: f.write(json.dumps(rec) + "\n")
        print(f"cid {cid} {rec.get('family')} ({rec.get('n')},{rec.get('s')}) {rec.get('status')} ngens {rec.get('ngens')} "
              f"idx {rec.get('max_index_complete')} maxD* {rec.get('maxD_star')} {rec['wall_s']}s", flush=True)

if __name__ == "__main__":
    main()
