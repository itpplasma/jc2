"""Campaign A merge: collect work/L{L}/t*.jsonl.gz into ck/L{L}.jsonl.gz.

usage: python3 merge.py RUNDIR L NTASK [--allow-missing]
exit 0: merged (prints CHILDREN n); 2: parents missing (retry); 3: storage cap;
4: final layer verdict written.
Missing parents with --allow-missing are copied to stuck/L{L}.jsonl.gz and the
layer is merged without them (recorded as UNRESOLVED in summary.jsonl).
"""
import sys, os, json, gzip, glob, time, shutil
import families, hstep

CAP_BYTES = int(os.environ.get('JC2_A_CAP_BYTES', 1_500_000_000))


def main():
    rundir, L, ntask = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    allow = '--allow-missing' in sys.argv
    cfg = json.load(open(os.path.join(rundir, 'config.json')))
    if L == 0:
        npar = 1
    else:
        with gzip.open(os.path.join(rundir, 'ck', 'L%d.jsonl.gz' % (L - 1)), 'rt') as fh:
            npar = sum(1 for _ in fh)
    got, secs, stats = {}, [], {}
    for f in glob.glob(os.path.join(rundir, 'work', 'L%d' % L, 't*.jsonl.gz')):
        try:
            with gzip.open(f, 'rt') as fh:
                for line in fh:
                    r = json.loads(line)
                    got[r['i']] = r['kids']
                    secs.append(r.get('sec', 0))
                    for k, v in r.get('stats', {}).items():
                        stats[k] = round(stats.get(k, 0) + v, 1)
        except (EOFError, OSError, ValueError):
            pass
    missing = [i for i in range(npar) if i not in got]
    if missing and not allow:
        print('MISSING', len(missing), missing[:20])
        sys.exit(2)
    if missing:
        os.makedirs(os.path.join(rundir, 'stuck'), exist_ok=True)
        with gzip.open(os.path.join(rundir, 'ck', 'L%d.jsonl.gz' % (L - 1)), 'rt') as fh, \
                gzip.open(os.path.join(rundir, 'stuck', 'L%d.jsonl.gz' % L), 'wt') as out:
            ms = set(missing)
            for i, line in enumerate(fh):
                if i in ms:
                    out.write(line)
    ck = os.path.join(rundir, 'ck', 'L%d.jsonl.gz' % L)
    kids = []
    with gzip.open(ck + '.tmp', 'wt') as out:
        for i in sorted(got):
            for k in got[i]:
                out.write(json.dumps(k, separators=(',', ':')) + '\n')
                kids.append((k['live'], k['nres'], k['meta'].get('sq'),
                             k['meta'].get('jdone'), k['meta'].get('gbto', 0)))
    os.replace(ck + '.tmp', ck)
    size = os.path.getsize(ck)
    row = {'L': L, 'parents': npar, 'children': len(kids), 'unresolved': len(missing),
           'live_min': min([k[0] for k in kids], default=None),
           'live_max': max([k[0] for k in kids], default=None),
           'resid_max': max([k[1] for k in kids], default=0),
           'open': sum(1 for k in kids if k[2] == 'open'),
           'jdone': sum(1 for k in kids if k[3]), 'gbto': sum(k[4] for k in kids),
           'sec_max': max(secs, default=0), 'sec_sum': round(sum(secs), 1),
           'stats': stats, 'bytes': size, 'time': time.strftime('%Y-%m-%d %H:%M:%S')}
    with open(os.path.join(rundir, 'summary.jsonl'), 'a') as fh:
        fh.write(json.dumps(row) + '\n')
    shutil.rmtree(os.path.join(rundir, 'work', 'L%d' % L), ignore_errors=True)
    old = os.path.join(rundir, 'ck', 'L%d.jsonl.gz' % (L - 2))
    if os.path.exists(old):
        os.remove(old)
    print('CHILDREN', len(kids))
    F = families.family(cfg['family'])
    Lmax = F['mk'](0).last_layer()
    if L == Lmax and kids:
        o = {'ms_timeout': cfg.get('ms_timeout', 900)}
        vs = []
        with gzip.open(ck, 'rt') as fh:
            for line in fh:
                vs.append(hstep.verdict(hstep.load(json.loads(line), F['mk'](Lmax)), o))
        res = {v: vs.count(v) for v in set(vs)}
        json.dump({'L': L, 'verdict': res, 'unresolved_total': None},
                  open(os.path.join(rundir, 'verdict.json'), 'w'))
        print('VERDICT', res)
        sys.exit(4)
    if size > CAP_BYTES:
        print('STORAGE_CAP', size)
        sys.exit(3)


if __name__ == '__main__':
    main()
