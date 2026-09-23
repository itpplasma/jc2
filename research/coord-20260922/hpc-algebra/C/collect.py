"""Compact status of campaign C.  usage: python3 collect.py [RUNS/C]
One line per (shape,k,p): verdict (EMPTY = no completion with J=x over GF(p)-bar;
NONEMPTY with certificate), depth reached of 5k-2, free parameters, residual equations."""
import sys, os, json, glob

base = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/jc2run/runs/C')
for d in sorted(glob.glob(os.path.join(base, '*_k*_p*')),
                key=lambda s: (int(s.split('_k')[1].split('_')[0]), s)):
    name = os.path.basename(d)
    rp = os.path.join(d, 'result.json')
    if os.path.exists(rp):
        r = json.load(open(rp))
        cert = r.get('cert')
        print('%-22s %-9s depth %d/%d nfree %d resid %d %.0fs%s' % (
            name, r['verdict'], r['depth'], 5 * r['k'] - 2, r['nfree'], r['resid'], r['sec'],
            (' cert j=%d/%d' % (cert['j'], cert['n'])) if cert else ''))
        continue
    last, phase = None, 'depth cascade'
    lp = os.path.join(d, 'log.txt')
    if os.path.exists(lp):
        for line in open(lp):
            if line.startswith('{'):
                last = json.loads(line)
            elif line.startswith('special'):
                phase = 'NONEMPTY search: ' + line.strip()
    k = int(name.split('_k')[1].split('_')[0])
    if last:
        if last['l'] == 5 * k - 2 and phase == 'depth cascade':
            phase = 'final msolve GB'
        print('%-22s running   depth %d/%d nfree %d resid %d rdeg %d | %s' % (
            name, last['l'], 5 * k - 2, last['nfree'], last['resid'], last['rdeg'], phase))
    else:
        print('%-22s started (no depth finished yet)' % name)
