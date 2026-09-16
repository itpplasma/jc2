#!/usr/bin/env python3
"""Deterministic fixed-F discovery menu; every failed support has an exact dual."""
import json,time,csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from poisson import *
ROOT=Path(__file__).resolve().parents[1]
MENU=[q,r,w,q+w,q-w,q+2*w,r+w,r-w,q+r,q-r,q+r+w,q+r-w,
      q*r+w,q*r-w,q+r*w,q+r*(2*w-1),r+q*w,r+q*(2*w-1),
      q*w+r*w+q,q+r+q*r*w,q**2+r+w,q+r**2+w,q**2+r*(2*w-1),
      r**2+q*(2*w-1),q*w+r,q*w-r,q+r+q**2*w,r+q+r**2*w,
      q**2*r+w,q*r**2+w,q+r+q*r,q+r+q*r+q*r*w]
SUPPORTS=[('axes11',support_staircase(1,1)),('triangle2',support_triangle(2)),
          ('triangle4',support_triangle(4)),('triangle6',support_triangle(6))]
def run(job):
    n,fi,si=job;t=time.monotonic();F=parse(MENU[fi],n);name,S=SUPPORTS[si]
    result=dual_solve(F,S,n)
    result.update(F_name=str(MENU[fi]),support_name=name,elapsed_seconds=round(time.monotonic()-t,6))
    return result
if __name__=='__main__':
    jobs=[(n,fi,si) for n in (2,4,6,8) for fi in range(len(MENU)) for si in range(len(SUPPORTS))]
    results=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for res in pool.map(run,jobs,chunksize=4):
            results.append(res)
            if res['status']=='EXACT_PAIR':
                (ROOT/'results'/'TERMINAL-CANDIDATE.json').write_text(json.dumps(res,indent=2)); raise RuntimeError('STOP: exact pair found; run native terminal protocol')
    groups=defaultdict(list)
    for i,res in enumerate(results):groups[res['dual_sha256']].append(i)
    summary={'status':'EXACT_DUAL_FOR_EVERY_LISTED_FAILURE','runs':len(results),'fixed_F_menu_size':len(MENU),
        'n_values':[2,4,6,8],'support_names':[a for a,b in SUPPORTS],
        'identical_dual_clusters':len(groups),'max_columns':max(a['columns'] for a in results),
        'max_rows':max(a['rows'] for a in results),'scope':'Named fixed F and named G support only; coefficient menu is not exhaustive.'}
    (ROOT/'results'/'fixed-F-duals.json').write_text(json.dumps({'summary':summary,'runs':results},indent=2)+'\n')
    (ROOT/'results'/'dual-patterns.json').write_text(json.dumps([{'dual_sha256':k,'run_indices':v,'count':len(v),'dual':results[v[0]]['dual']} for k,v in sorted(groups.items())],indent=2)+'\n')
    print(json.dumps(summary,indent=2))
