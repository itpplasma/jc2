#!/usr/bin/env python3
"""Third pass (writes results_fam.json, merged into results.json after the
run): the
normalized local stage in the alpha_1 = 1 family formulation
(family_system): L_fam (with 3 theta^2 = d) and L0_fam (theta free), for
every three-location profile.  Independent of the root-coordinate systems
of pass 1 (different normalization, N_T eliminated symbolically)."""
import json
import os
import time

import t9_mixed_three_location_lib as M
import t9_route_b_sector_cas_lib as L9

OUT = M.TRANSCRIPTS
JSON = os.path.join(OUT, 'results_fam.json')
rec = json.load(open(JSON)) if os.path.exists(JSON) else {}


def run(tagname, syms, polys, cap):
    path = os.path.join(OUT, tagname + '.ms')
    n = L9.write_ms(path, syms, polys, 0)
    h = L9.sha256(path)
    v, dt = L9.run_msolve(path, path[:-3] + '.msout.txt', threads=4,
                          timeout=cap)
    return {'verdict': v, 'seconds': round(dt, 2), 'nvars': len(syms),
            'ngens': n, 'sha256': h}


t0 = time.monotonic()
for stratum, ds in (('mnz', (3, 4, 5)), ('m0', (5, 6, 7))):
    for d in ds:
        for pr in M.profiles3(d, stratum):
            tg = M.tag(pr)
            if tg in rec:
                continue
            fam = M.family(pr)
            r = {}
            syms, polys = M.family_system(pr, fam, with_theta=True)
            r['L_fam'] = run(tg + '_famL', syms, polys, 300)
            syms, polys = M.family_system(pr, fam, with_theta=False)
            r['L0_fam'] = run(tg + '_famL0', syms, polys, 300)
            print(tg, 'L_fam', r['L_fam']['verdict'], r['L_fam']['seconds'],
                  'L0_fam', r['L0_fam']['verdict'], r['L0_fam']['seconds'],
                  flush=True)
            rec[tg] = r
            json.dump(rec, open(JSON, 'w'), indent=1, sort_keys=True)
print('total seconds', round(time.monotonic() - t0, 1))
