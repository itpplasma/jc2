#!/usr/bin/env python3
"""Collect rhoenum/postfilter results. usage: collect.py ITEMDIR [ITEMDIR ...] [-v]
For each job table ITEMDIR/jobs*.txt it reports per (NAME, MU): finished/expected tasks,
summed DONE statistics, summed postfilter COUNTS, and every SEED line. Any SEED line is a
counterexample seed at the packet's filter level and is printed under a loud banner.
Compact by default (one line per (NAME, MU) group, only incomplete or seeded groups
in detail); -v lists every group."""
import glob, gzip, os, re, sys
from collections import defaultdict

verbose = '-v' in sys.argv
dirs = [d for d in sys.argv[1:] if d != '-v']
seeds, rows = [], []
for d in dirs:
    exp = defaultdict(set)
    for tab in sorted(glob.glob(os.path.join(d, 'jobs*.txt'))):
        for line in open(tab):
            f = line.split()
            if len(f) >= 7: exp[(f[0] + '_' + f[6].replace('-', '').replace(',', ''), int(f[2]))].add(int(f[4]))
    for (name, mu), tasks in sorted(exp.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        base = os.path.join(d, 'out', name, f'mu{mu}')
        st = defaultdict(int); cnt = {}; done = 0; running = 0; relfail = 0
        for t in tasks:
            pf = os.path.join(base, f't{t}.pf')
            if os.path.exists(pf):
                txt = open(pf).read()
                if 'COUNTS' not in txt: continue
                done += 1
                for l in txt.splitlines():
                    if l.startswith('SEED'): seeds.append(f'{d}/{name} mu={mu} task={t}: {l[:400]}')
                    if l.startswith('RELFAIL'): relfail += 1
                m = re.search(r'rec\((.*)\)', txt.replace('\n', ' '))
                if m:
                    for k, v in re.findall(r'(\w+) := (\d+)', m.group(1)): cnt[k] = cnt.get(k, 0) + int(v)
                for ext in ('.out.gz', '.out'):
                    p = os.path.join(base, f't{t}{ext}')
                    if os.path.exists(p):
                        op = gzip.open if ext.endswith('gz') else open
                        with op(p, 'rt') as fh:
                            for l in fh:
                                if l.startswith('DONE'):
                                    for k, v in re.findall(r'(\w+)=(-?\d+)', l):
                                        if k in ('nodes', 'leaves', 'canon', 'pass', 'secs'): st[k] += int(v)
                        break
            elif os.path.exists(os.path.join(base, f't{t}.out')):
                running += 1
        status = 'COMPLETE' if done == len(tasks) else f'{done}/{len(tasks)} done, {running} started'
        row = (f'{d}/{name} mu={mu}: {status}; nodes={st["nodes"]} canon={st["canon"]} '
               f'budgetpass={st["pass"]} cpu_s={st["secs"]}; filters '
               + ' '.join(f'{k}={v}' for k, v in cnt.items())
               + (f' RELFAIL={relfail} (ENGINE BUG)' if relfail else ''))
        rows.append((done == len(tasks), row))
complete = sum(1 for c, _ in rows if c)
print(f'groups: {len(rows)} total, {complete} complete, {len(rows) - complete} incomplete')
shown = 0
for c, r in rows:
    if verbose or 'RELFAIL' in r or (not c and shown < 10):
        print(r); shown += (not c)
if not verbose and len(rows) - complete > shown: print(f'... {len(rows) - complete - shown} more incomplete groups (-v lists all)')
if not verbose:
    for c, r in rows[-5:]:
        if c: print(r)
if seeds:
    print('!' * 78)
    print(f'!!!  {len(seeds)} SURVIVING RHO(S): COUNTEREXAMPLE SEED(S) AT THIS FILTER LEVEL  !!!')
    print('!' * 78)
    for s in seeds[:50]: print(s)
    if len(seeds) > 50: print(f'... {len(seeds) - 50} more (use grep ^SEED on the .pf files)')
else:
    print('no SEED line in any finished task')
