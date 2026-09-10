"""Exact bounded two-lower search in the (72,108) target rectangle."""
import gzip
import json
import time
from itertools import combinations, product
from pathlib import Path
from flint import fmpq as F
import search

HERE=Path(__file__).resolve().parent
search.SUPPORT=[(i,j) for i in range(49) for j in range(61) if i or j]

def main():
    start=time.monotonic()
    lower=[(r,s) for r in range(7) for s in range(13) if (r,s) not in [(0,0),(1,0)]]
    records=[]
    for first,second in combinations(lower,2):
        for c,d in product([-1,1],repeat=2):
            p=[[1,0,1],[32,40,1],[*first,c],[*second,d]]
            result=search.solve({(r,s):F(v) for r,s,v in p})
            records.append({'p':p,**result})
            if len(records)%2000==0:
                print(json.dumps({'completed':len(records),'seconds':round(time.monotonic()-start,2)}),flush=True)
    with gzip.open(HERE/'two-lower-target-certificates.json.gz','wt') as out:
        json.dump({'sector':[4,5,8,12],'Q_rectangle':[[0,48],[0,60]],
                   'lower_window':[[0,6],[0,12]],'coefficients':[-1,1],'cases':records},out,sort_keys=True)
    summary={'cases':len(records),'excluded':sum(r['status']=='excluded' for r in records),
             'candidates':[r for r in records if r['status']=='candidate'],
             'seconds':round(time.monotonic()-start,3),
             'scope':'all distinct lower exponent pairs in [0,6]x[0,12] except constant and x, coefficients +/-1; all complex Q in [0,48]x[0,60]'}
    (HERE/'two-lower-target-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)

if __name__=='__main__':main()
