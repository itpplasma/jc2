"""In-process layer-synchronous cascade with resumable checkpoints (campaign B,
controls).  Same per-branch code path (hstep.step, dump/load, mk(Lstop=L)) as
the campaign-A array tasks.

usage: python3 runner.py FAMILY CKDIR [--lend N] [--nosq] [--nomsolve]
         [--ms-timeout S] [--max-states N] [--tlimit S]
Checkpoints: CKDIR/L{L}.jsonl.gz = all branch states after layer L (complete);
CKDIR/part_L{L}.jsonl.gz = parents of layer L already processed (one line per
parent, appended and flushed per parent).  Restart = same command.
CKDIR/summary.jsonl gets one row per layer; CKDIR/result.json the final state.
"""
import sys, os, json, gzip, time, argparse
sys.setrecursionlimit(10000)
import families, hstep


def read_layer(path):
    with gzip.open(path, 'rt') as fh:
        return [json.loads(l) for l in fh if l.strip()]


def write_atomic(path, rows):
    tmp = path + '.tmp'
    with gzip.open(tmp, 'wt') as fh:
        for r in rows:
            fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    os.replace(tmp, path)


def opts_for(fam, a):
    F = families.family(fam)
    o = {'msolve': not a.nomsolve, 'ms_timeout': a.ms_timeout,
         'sq_q': None if a.nosq else F['sq_q']}
    if o['sq_q']:
        o['sq_jmax'] = hstep.sq_info(F['mk'](None), o['sq_q'])[1]
    return F, o


def process_parent(F, o, d, L, stats):
    C = F['mk'](L)
    S = hstep.fresh(C, o['sq_q'] is not None) if d is None else hstep.load(d, C)
    kids = hstep.step(S, L, o, stats)
    return [hstep.dump(K, L) for K in kids]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('family'); ap.add_argument('ckdir')
    ap.add_argument('--lend', type=int, default=None)
    ap.add_argument('--nosq', action='store_true')
    ap.add_argument('--nomsolve', action='store_true')
    ap.add_argument('--ms-timeout', type=float, default=600)
    ap.add_argument('--max-states', type=int, default=200000)
    ap.add_argument('--tlimit', type=float, default=1e12)
    a = ap.parse_args()
    os.makedirs(a.ckdir, exist_ok=True)
    F, o = opts_for(a.family, a)
    Lmax = F['mk'](0).last_layer()
    Lend = Lmax if a.lend is None else min(a.lend, Lmax)
    done = [int(f[1:-9]) for f in os.listdir(a.ckdir)
            if f.startswith('L') and f.endswith('.jsonl.gz')]
    L0 = max(done) + 1 if done else 0
    states = read_layer(os.path.join(a.ckdir, 'L%d.jsonl.gz' % (L0 - 1))) if done else [None]
    t0 = time.time()
    status = 'RUNNING'
    L = L0 - 1
    for L in range(L0, Lend + 1):
        if not states:
            break
        stats = hstep.new_stats()
        part = os.path.join(a.ckdir, 'part_L%d.jsonl.gz' % L)
        got = {}
        if os.path.exists(part):
            try:
                for r in read_layer(part):
                    got[r['i']] = r['kids']
            except (EOFError, OSError, ValueError):
                pass                              # torn tail: redo those parents
        tl = time.time()
        with gzip.open(part, 'at') as fh:
            for i, d in enumerate(states):
                if i in got:
                    continue
                got[i] = process_parent(F, o, d, L, stats)
                fh.write(json.dumps({'i': i, 'kids': got[i]}, separators=(',', ':')) + '\n')
                fh.flush()
                if time.time() - t0 > a.tlimit:
                    print('TLIMIT during layer', L, flush=True)
                    return
        new = [k for i in range(len(states)) for k in got[i]]
        write_atomic(os.path.join(a.ckdir, 'L%d.jsonl.gz' % L), new)
        os.remove(part)
        lv = [k['live'] for k in new] or [None]
        row = {'L': L, 'parents': len(states), 'children': len(new),
               'live_min': min(lv), 'live_max': max(lv),
               'resid_max': max([k['nres'] for k in new] or [0]),
               'open': sum(1 for k in new if k['meta'].get('sq') == 'open'),
               'jdone': sum(1 for k in new if k['meta'].get('jdone')),
               'gbto': sum(k['meta'].get('gbto', 0) for k in new),
               't_layer': round(time.time() - tl, 1), 'stats': stats,
               'time': time.strftime('%Y-%m-%d %H:%M:%S')}
        with open(os.path.join(a.ckdir, 'summary.jsonl'), 'a') as fh:
            fh.write(json.dumps(row) + '\n')
        print(json.dumps(row), flush=True)
        # keep only the last two complete layers on disk
        old = os.path.join(a.ckdir, 'L%d.jsonl.gz' % (L - 2))
        if os.path.exists(old):
            os.remove(old)
        states = new
        if len(states) > a.max_states:
            status = 'BRANCH_CAP'
            break
    res = {'family': a.family, 'Lmax': Lmax, 'Lend': Lend, 'status': status}
    if not states:
        res['status'] = 'ALL_BRANCHES_DEAD'
        res['verdict'] = 'EMPTY'
    elif status == 'RUNNING' and L == Lmax:
        vs = [hstep.verdict(hstep.load(d, F['mk'](Lmax)), o) for d in states]
        res['status'] = 'FINAL'
        res['verdict'] = {v: vs.count(v) for v in set(vs)}
    elif status == 'RUNNING':
        res['status'] = 'REACHED_LEND'
    res['last_layer'] = L
    res['branches'] = len(states)
    with open(os.path.join(a.ckdir, 'result.json'), 'w') as fh:
        json.dump(res, fh)
    print('RESULT', json.dumps(res), flush=True)


if __name__ == '__main__':
    main()
