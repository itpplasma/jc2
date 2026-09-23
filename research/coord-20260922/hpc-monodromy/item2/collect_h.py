#!/usr/bin/env python3
"""Collect item 2 (R7(v) sole-active Hurwitz census). usage: collect_h.py [ITEM2DIR]"""
import glob, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else '.'
seeds = []
for line in open(os.path.join(d, 'jobs_h.txt')):
    mu, r, typ, mem = line.split()
    o = os.path.join(d, 'out', f'h_{mu}_{r}_{typ.replace(",", "-")}.txt')
    st = 'NOT STARTED'
    if os.path.exists(o):
        done = [l for l in open(o) if l.startswith('DONE')]
        st = done[0].strip() if done else 'RUNNING/INCOMPLETE'
    summ = ''
    if os.path.exists(o + '.flt'):
        L = open(o + '.flt').read().splitlines()
        summ = L[-1] if L else ''
        seeds += [f'mu={mu} r={r} type={typ}: {l[:300]}' for l in L if l.startswith('PRE-LAT SEED')]
    print(f'mu={mu} r={r} type={typ}: {st[5:60]} | {summ[2:100]}')
if seeds:
    print('!' * 78); print(f'!!!  {len(seeds)} PRE-LAT SEED ORBIT(S): survive MG,CB,CUSP,(D),(B),COL,GEN,INF,F1  !!!')
    print('!!!  decisive remaining test: LAT/MLAT on the cusp-pair link H_1 (SA8 s.3-4)   !!!'); print('!' * 78)
    from collections import Counter
    for k, v in Counter(x.split(':')[0] for x in seeds).items(): print(f'  {k}: {v} orbit(s)')
    for s in seeds[:8]: print('  ' + s[:170])
    print('  (full lines: grep "PRE-LAT SEED" out/*.flt)')
    print('note: mu=8 type 4 reproduces the SA8 orbit (40 classes, P=8-cycle), excluded by LAT (Opus IPWS).')
