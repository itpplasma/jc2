"""Repeated exposed face, original strip, and full remaining mate equations."""
import gzip
import hashlib
import json
import os
import signal
import time
from itertools import product
from pathlib import Path
from flint import fmpq as F
import search

# Both aligned extreme rows and the original signed strip are retained.
search.SUPPORT=[(i,j) for i in range(48) for j in range(i+13) if i or j]+[(48,60)]
assert len(search.SUPPORT)==1752
shard=int(os.environ['SLURM_ARRAY_TASK_ID'])+int(os.environ['SHARD_OFFSET'])
root=Path('runs')/str(shard);root.mkdir(parents=True,exist_ok=True)
start=time.monotonic();complete=True;last_id=None
counts={'excluded':0,'candidate':0,'unresolved':0}
def alarm(*_):raise TimeoutError('10-second case bound')
signal.signal(signal.SIGALRM,alarm)
case_id=-1
with gzip.open(root/'certificates.jsonl.gz','wt') as out:
    for r in range(2,31,2):
        for s in range(2,9):
            for u in range(r+1):
                for sigma,d,e in product([-1,1],repeat=3):
                    case_id+=1
                    if case_id%32!=shard:continue
                    if time.monotonic()-start>1100:complete=False;break
                    p=[[1,0,1],[32,40,1],[r,0,1],[16+r//2,20,2*sigma],[0,s,d],[u,1,e]]
                    signal.alarm(10)
                    try:result=search.solve({(i,j):F(v) for i,j,v in p})
                    except TimeoutError:result={'status':'unresolved','reason':'case deadline'}
                    finally:signal.alarm(0)
                    counts[result['status']]+=1;last_id=case_id
                    out.write(json.dumps({'id':case_id,'p':p,**result},sort_keys=True)+'\n')
                    if sum(counts.values())%25==0:
                        out.flush();(root/'progress.json').write_text(json.dumps({'shard':shard,'counts':counts,'last_id':last_id}))
                if not complete:break
            if not complete:break
        if not complete:break
summary={'domain':'target-repeated-face-six-v1','shard':shard,'enumeration_complete':complete,
         'counts':counts,'last_id':last_id,'seconds':time.monotonic()-start,
         'Q_unknowns':len(search.SUPPORT),'results_status':'pending independent original-bracket replay'}
(root/'status.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary),flush=True)
