"""Bounded cluster shards: full interior two-lower support, exact certificates."""
import gzip
import json
import os
import signal
import time
from itertools import combinations, product
from pathlib import Path
from flint import fmpq as F
import search

search.SUPPORT=[(i,j) for i in range(49) for j in range(61) if i or j]
shard=int(os.environ['SLURM_ARRAY_TASK_ID'])+int(os.environ['SHARD_OFFSET'])
root=Path('runs')/str(shard)
root.mkdir(parents=True,exist_ok=True)
start=time.monotonic()
counts={'excluded':0,'candidate':0,'unresolved':0}
def alarm(*_): raise TimeoutError('per-case 10 second limit')
signal.signal(signal.SIGALRM,alarm)
lower=[(r,s) for r in range(32) for s in range(40) if (r,s) not in [(0,0),(1,0)]]
case_id=-1
complete=True
with gzip.open(root/'certificates.jsonl.gz','wt') as out:
    for first,second in combinations(lower,2):
        for c,d in product([-1,1],repeat=2):
            case_id+=1
            if case_id%256!=shard: continue
            if time.monotonic()-start>1100:
                complete=False
                break
            p=[[1,0,1],[32,40,1],[*first,c],[*second,d]]
            signal.alarm(10)
            try: result=search.solve({(r,s):F(v) for r,s,v in p})
            except TimeoutError: result={'status':'unresolved','reason':'per-case deadline'}
            finally: signal.alarm(0)
            counts[result['status']]+=1
            out.write(json.dumps({'id':case_id,'p':p,**result},sort_keys=True)+'\n')
            if sum(counts.values())%100==0:
                out.flush()
                (root/'progress.json').write_text(json.dumps({'shard':shard,'counts':counts,'last_id':case_id}))
        if not complete: break
summary={'shard':shard,'enumeration_complete':complete,'counts':counts,
         'seconds':time.monotonic()-start,'last_id':case_id,
         'global_cases':len(lower)*(len(lower)-1)*2,
         'scope':'P=x+x32y40+/-xr ys+/-xu yv; distinct lower exponents in [0,31]x[0,39] exceptconstant,x; Qrectangle48,60',
         'certificate_verification':'pending independent local replay'}
(root/'status.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary),flush=True)
