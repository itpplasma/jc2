"""Campaign A array task: solve layer L for the parents i with i % NTASK == TASK.

usage: python3 task.py RUNDIR L TASK NTASK
RUNDIR/config.json : {"family", "sq", "msolve", "ms_timeout"}
reads  RUNDIR/ck/L{L-1}.jsonl.gz   (L = 0: the root)
writes RUNDIR/work/L{L}/t{TASK}.jsonl.gz, one line {"i", "kids", "sec", "stats"} per
parent, flushed per parent (resume = rerun; finished parents are skipped).
"""
import sys, os, json, gzip, time
sys.setrecursionlimit(10000)
import families, hstep


def main():
    rundir, L, task, ntask = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    cfg = json.load(open(os.path.join(rundir, 'config.json')))
    F = families.family(cfg['family'])
    o = {'msolve': cfg.get('msolve', True), 'ms_timeout': cfg.get('ms_timeout', 900),
         'sq_q': F['sq_q'] if cfg.get('sq', True) else None}
    if o['sq_q']:
        o['sq_jmax'] = hstep.sq_info(F['mk'](None), o['sq_q'])[1]
    if L == 0:
        parents = [None]
    else:
        parents = []
        with gzip.open(os.path.join(rundir, 'ck', 'L%d.jsonl.gz' % (L - 1)), 'rt') as fh:
            for i, line in enumerate(fh):
                parents.append(json.loads(line) if i % ntask == task else None)
    wd = os.path.join(rundir, 'work', 'L%d' % L)
    os.makedirs(wd, exist_ok=True)
    out = os.path.join(wd, 't%d.jsonl.gz' % task)
    done = set()
    if os.path.exists(out):
        try:
            with gzip.open(out, 'rt') as fh:
                for line in fh:
                    done.add(json.loads(line)['i'])
        except (EOFError, OSError, ValueError):
            # torn gzip tail: keep the readable prefix
            good = []
            try:
                with gzip.open(out, 'rt') as fh:
                    for line in fh:
                        good.append(json.loads(line))
            except (EOFError, OSError, ValueError):
                pass
            with gzip.open(out + '.tmp', 'wt') as fh:
                for r in good:
                    fh.write(json.dumps(r, separators=(',', ':')) + '\n')
            os.replace(out + '.tmp', out)
            done = {r['i'] for r in good}
    mine = [i for i in range(len(parents)) if i % ntask == task and i not in done]
    print('layer', L, 'task', task, 'parents', len(mine), 'already', len(done), flush=True)
    with gzip.open(out, 'at') as fh:
        for i in mine:
            t0 = time.time()
            st = hstep.new_stats()
            C = F['mk'](L)
            d = parents[i]
            S = hstep.fresh(C, o['sq_q'] is not None) if d is None else hstep.load(d, C)
            kids = [hstep.dump(K, L) for K in hstep.step(S, L, o, st)]
            sec = round(time.time() - t0, 1)
            st['ms_time'] = round(st['ms_time'], 1)
            fh.write(json.dumps({'i': i, 'kids': kids, 'sec': sec, 'stats': st},
                                separators=(',', ':')) + '\n')
            fh.flush()
            print('parent', i, 'kids', len(kids), 'sec', sec, st, flush=True)


if __name__ == '__main__':
    main()
