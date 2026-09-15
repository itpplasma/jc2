#!/usr/bin/env python3
"""Driver: msolve decisions for every three-location profile (both strata,
three smallest d each).  Writes controller-uniform/cas-pipeline/
t9-mixed-three/results.json (verdicts, seconds, input hashes).  Local runs
are capped (timeout <= 600 s each); a TIMEOUT is recorded, never read as a
verdict.  Usage: python3 t9_mixed_three_location_run.py [--quick]"""
import json
import os
import sys
import time

import t9_mixed_three_location_lib as M
import t9_route_b_sector_cas_lib as L9

QUICK = '--quick' in sys.argv
OUT = M.TRANSCRIPTS
os.makedirs(OUT, exist_ok=True)
JSON = os.path.join(OUT, 'results.json')
rec = {}
if os.path.exists(JSON):
    rec = json.load(open(JSON))


def run(tagname, syms, polys, cap):
    path = os.path.join(OUT, tagname + '.ms')
    n = L9.write_ms(path, syms, polys, 0)
    h = L9.sha256(path)
    v, dt = L9.run_msolve(path, path[:-3] + '.msout.txt', threads=4,
                          timeout=cap)
    return {'verdict': v, 'seconds': round(dt, 2), 'nvars': len(syms),
            'ngens': n, 'sha256': h}


PLAN = [('mnz', (3, 4, 5)), ('m0', (5, 6, 7))]
t0 = time.monotonic()
for stratum, ds in PLAN:
    for d in ds:
        for pr in M.profiles3(d, stratum):
            tg = M.tag(pr)
            r = rec.get(tg, {'k': pr['k'], 'H': list(pr['H']),
                             'J': [list(x) for x in pr['J']],
                             'feasible': pr['feasible'],
                             't': pr['t'], 'u': pr['u'], 's': pr['s']})
            if 'L_norm' not in r:
                syms, polys = M.system(pr, 'L', normalized=True)
                r['L_norm'] = run(tg + '_Ln', syms, polys, 300)
                print(tg, 'L_norm', r['L_norm']['verdict'],
                      r['L_norm']['seconds'], flush=True)
            if r['L_norm']['verdict'] != 'EMPTY' and 'P_norm' not in r:
                syms, polys = M.system(pr, 'P', normalized=True)
                r['P_norm'] = run(tg + '_Pn', syms, polys, 600)
                print(tg, 'P_norm', r['P_norm']['verdict'],
                      r['P_norm']['seconds'], flush=True)
            if 'L_relaxed' not in r and not QUICK:
                syms, polys = M.system(pr, 'L', normalized=False)
                r['L_relaxed'] = run(tg + '_Lr', syms, polys, 60)
                print(tg, 'L_relaxed', r['L_relaxed']['verdict'],
                      r['L_relaxed']['seconds'], flush=True)
            if 'F' not in r and not QUICK and (
                    (stratum == 'mnz' and d <= 4) or
                    (stratum == 'm0' and d <= 6)):
                syms, polys = M.full_system(pr)
                r['F'] = run(tg + '_F', syms, polys, 120)
                print(tg, 'F', r['F']['verdict'], r['F']['seconds'],
                      flush=True)
            rec[tg] = r
            json.dump(rec, open(JSON, 'w'), indent=1, sort_keys=True)
print('total seconds', round(time.monotonic() - t0, 1))
