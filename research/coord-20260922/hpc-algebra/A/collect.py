"""Compact status of campaign-A/B chains.  usage: python3 collect.py RUNDIR [RUNDIR ...]
One line per run: family, last merged layer, parents->children, live-variable range,
max residual equations, open (square-split) branches, J-layer branches, unresolved
(stuck) parents so far, checkpoint size, DONE marker, verdict (if the last layer ran)."""
import sys, os, json, glob

for rd in sys.argv[1:]:
    cfgp = os.path.join(rd, 'config.json')
    if not os.path.exists(cfgp):
        continue
    fam = os.path.basename(os.path.normpath(rd))
    rows = [json.loads(l) for l in open(os.path.join(rd, 'summary.jsonl'))] \
        if os.path.exists(os.path.join(rd, 'summary.jsonl')) else []
    done = open(os.path.join(rd, 'DONE')).read().strip() if os.path.exists(os.path.join(rd, 'DONE')) else 'running'
    ver = json.load(open(os.path.join(rd, 'verdict.json')))['verdict'] if os.path.exists(os.path.join(rd, 'verdict.json')) else '-'
    work = sorted(glob.glob(os.path.join(rd, 'work', 'L*')))
    if not rows:
        print('%-16s no layer merged yet; work=%s; %s' % (fam, [os.path.basename(w) for w in work], done))
        continue
    r = rows[-1]
    unres = sum(x.get('unresolved', 0) for x in rows)
    print('%-16s L=%-3d %5d->%-6d live %s..%s resid<=%s open=%s jdone=%s unresolved=%d gbto=%s ck=%.1fMB cpu=%.0fs | %s | verdict %s%s' % (
        fam, r['L'], r['parents'], r['children'], r['live_min'], r['live_max'], r['resid_max'],
        r.get('open'), r.get('jdone'), unres, r.get('gbto'), r['bytes'] / 1e6, r.get('sec_sum', 0),
        done, ver, (' | in progress ' + os.path.basename(work[-1])) if work else ''))
