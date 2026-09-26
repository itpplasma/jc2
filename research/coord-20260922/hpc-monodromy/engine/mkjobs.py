#!/usr/bin/env python3
"""Append rhoenum job lines. usage: mkjobs.py TABLE PRESDIR MUMIN MUMAX FLAGS NAME [NAME ...]
Env SINGLE_UPTO=M forces 1 task for mu<=M; env SCALE=k multiplies NT (k=2,4,..);
env NTCAP=n caps NT; env PF=r6 appends the postfilter selector column.
Chunk schedule (NT tasks split at DFS depth SPLIT): mu<=12: 1 task; 13-14: 8 @6;
15-16: 32 @8; 17-18: 128 @10; 19-20: 256 @12; >20: 512 @12."""
import os, sys
SINGLE = int(os.environ.get('SINGLE_UPTO', '12')); PFC = (' ' + os.environ['PF']) if os.environ.get('PF') else ''; SCALE = int(os.environ.get('SCALE', '1')); NTCAP = int(os.environ.get('NTCAP', '100000'))
def sched(mu):
    if mu <= SINGLE: return 1, 0
    nt, sp = sched0(mu)
    return min(nt * SCALE, NTCAP), sp + (2 if SCALE > 2 else 0)
def sched0(mu):
    if mu <= 12: return 1, 0
    if mu <= 14: return 8, 6
    if mu <= 16: return 32, 8
    if mu <= 18: return 128, 10
    if mu <= 20: return 256, 12
    return 512, 12
tab, presdir, lo, hi, flags = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
n = 0
with open(tab, 'a') as f:
    for mu in range(lo, hi + 1):
        for name in sys.argv[6:]:
            nt, sp = sched(mu)
            for t in range(nt):
                f.write(f"{name} {presdir} {mu} {nt} {t} {sp} {flags}{PFC}\n"); n += 1
print(f"appended {n} lines to {tab}")
