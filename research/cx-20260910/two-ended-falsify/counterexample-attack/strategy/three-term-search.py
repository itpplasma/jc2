"""Pilot after line/axis gates: r=s=2, all u and sign coefficients."""
import gzip
import json
import signal
import sys
import time
from itertools import product
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'sparse'))
sys.path.insert(0,str(HERE.parent/'coverage'))
import search
import ledger
search.SUPPORT=[(i,j) for i in range(49) for j in range(61) if i or j]
def timeout(*_):raise TimeoutError('10 second per-case bound')
signal.signal(signal.SIGALRM,timeout)
start=time.monotonic()
records=[]
for u in range(32):
    for c,d,e in product([-1,1],repeat=3):
        p=[[1,0,1],[32,40,1],[2,0,c],[0,2,d],[u,1,e]]
        signal.alarm(10)
        try:result=search.solve({(r,s):search.F(v) for r,s,v in p})
        except TimeoutError:result={'status':'unresolved'}
        finally:signal.alarm(0)
        record={'p':p,**result}
        if result['status']=='excluded':assert ledger.verify(record)
        records.append(record)
with gzip.open(HERE/'three-term-certificates.json.gz','wt') as out:
    json.dump({'domain':'target-three-r2-s2-v1','u':[0,31],
               'coefficients':[-1,1],'Q_rectangle':[[0,48],[0,60]],'cases':records},out,sort_keys=True)
summary={'domain':'target-three-r2-s2-v1','cases':len(records),
         'counts':{k:sum(r['status']==k for r in records) for k in ['excluded','candidate','unresolved']},
         'seconds':round(time.monotonic()-start,3),
         'excluded_certificates':'all replayed using separate adjoint implementation',
         'scope':'fixed r=s=2, u0..31, signs±1; boundedQrectangle; NOTwholethree-termfamily'}
(HERE/'three-term-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
