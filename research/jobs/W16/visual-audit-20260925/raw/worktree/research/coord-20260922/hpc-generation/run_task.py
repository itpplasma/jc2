# run_task.py CAMPAIGN FIRST_CID PER_TASK BUDGET_S -- one Slurm array task: curves FIRST_CID + task*PER_TASK + k,
# k < PER_TASK; one JSON line per curve in $RUNS/CAMPAIGN/res/task_<task>.jsonl (resume: finished cids skipped).
# A curve whose complete walk finds NO clean chamber is written to $RUNS/CAMPAIGN/FLAGS/cid_<cid>.json and printed
# loudly (rule A = published chain.py rule; rule B = true unibranch bad points; rule B is structurally dirty for
# curves with folds, so the no-fold falsification flag is  nofold and complete and (cleanA == 0 or cleanB == 0)).
import sys, os, json, time, signal, traceback
import curves, job

class Timeout(Exception):
    pass

def _alarm(sig, frm):
    raise Timeout()

def main():
    camp, first, per, budget = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    task = int(os.environ.get("SLURM_ARRAY_TASK_ID", sys.argv[5] if len(sys.argv) > 5 else 0))
    base = os.path.join(os.environ["RUNS"], camp)
    os.makedirs(os.path.join(base, "res"), exist_ok=True); os.makedirs(os.path.join(base, "FLAGS"), exist_ok=True)
    out = os.path.join(base, "res", f"task_{task:05d}.jsonl")
    done = set()
    if os.path.exists(out):
        for l in open(out):
            try: done.add(json.loads(l)["cid"])
            except Exception: pass
    signal.signal(signal.SIGALRM, _alarm)
    for k in range(per):
        cid = first + task * per + k
        if cid in done: continue
        T = time.time()
        m = curves.make(cid)
        if m is None:
            rec = dict(cid=cid, status="gen-failed")
        else:
            signal.alarm(int(budget * 1.5) + 600)
            try:
                rec = job.run_curve(m, budget=budget)
            except Timeout:
                rec = dict(m, status="timeout")
            except Exception as e:
                rec = dict(m, status=f"error {type(e).__name__} {str(e)[:100]}", tb=traceback.format_exc()[-400:])
            signal.alarm(0)
        rec.setdefault("status", "complete"); rec["wall_s"] = round(time.time() - T, 1)
        rec["host"] = os.uname().nodename; rec["job"] = os.environ.get("SLURM_ARRAY_JOB_ID", "local")
        flag = (rec.get("status") == "complete" and rec.get("nofold") and (rec.get("cleanA") == 0 or rec.get("cleanB") == 0)) \
            or (rec.get("status") == "complete" and rec.get("cleanA") == 0)
        if flag:
            json.dump(rec, open(os.path.join(base, "FLAGS", f"cid_{cid}.json"), "w"))
            print(f"!!!!! NO CLEAN CHAMBER: cid {cid} {rec.get('family')} ({rec.get('n')},{rec.get('s')}) "
                  f"cleanA {rec.get('cleanA')} cleanB {rec.get('cleanB')} of {rec.get('chambers')} !!!!!", flush=True)
        if rec.get("seed") is None: rec.pop("seed", None)
        with open(out, "a") as f: f.write(json.dumps(rec) + "\n")
        print(f"cid {cid} {rec.get('family')} ({rec.get('n')},{rec.get('s')}) {rec['status']} ch {rec.get('chambers')} "
              f"A {rec.get('cleanA')} B {rec.get('cleanB')} {rec['wall_s']}s", flush=True)

if __name__ == "__main__":
    main()
