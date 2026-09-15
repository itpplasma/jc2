#!/usr/bin/env python3
"""Second pass (writes results_l0p0.json, merged into results.json after the
run): stages L0 (normalized local data WITHOUT theta^2 = d/3) and
P0 (L0 + polynomiality of A, theta free) for every three-location profile,
to isolate which condition is load-bearing."""
import json
import os
import time

import t9_mixed_three_location_lib as M
import t9_route_b_sector_cas_lib as L9

OUT = M.TRANSCRIPTS
JSON = os.path.join(OUT, 'results_l0p0.json')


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
            rec = json.load(open(JSON)) if os.path.exists(JSON) else {}
            r = rec.get(tg, {})
            if 'L0_norm' not in r:
                syms, polys = M.system(pr, 'L', True, with_theta=False)
                r['L0_norm'] = run(tg + '_L0n', syms, polys, 180)
                print(tg, 'L0_norm', r['L0_norm']['verdict'],
                      r['L0_norm']['seconds'], flush=True)
            if 'P0_norm' not in r and r['L0_norm']['verdict'] != 'EMPTY':
                syms, polys = M.system(pr, 'P', True, with_theta=False)
                r['P0_norm'] = run(tg + '_P0n', syms, polys, 300)
                print(tg, 'P0_norm', r['P0_norm']['verdict'],
                      r['P0_norm']['seconds'], flush=True)
            rec = json.load(open(JSON)) if os.path.exists(JSON) else {}
            rec.setdefault(tg, {}).update(r)
            json.dump(rec, open(JSON, 'w'), indent=1, sort_keys=True)
print('total seconds', round(time.monotonic() - t0, 1))
