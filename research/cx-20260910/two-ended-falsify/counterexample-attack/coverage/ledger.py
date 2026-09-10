"""Stable case IDs and exact certificate ingestion; progress is not coverage."""
import argparse
import bisect
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
LANE=HERE.parent
LOWER=[(r,s) for r in range(32) for s in range(40) if (r,s) not in [(0,0),(1,0)]]
N=len(LOWER)
STARTS=[i*(2*N-i-1)//2 for i in range(N)]
TOTAL=2*N*(N-1)
SPEC={'id':'target-two-interior-v1','fixed_P':[[1,0,1],[32,40,1]],
      'lower_rectangle':[[0,31],[0,39]],'excluded_lower':[[0,0],[1,0]],
      'lower_terms':2,'coefficient_order':[[-1,-1],[-1,1],[1,-1],[1,1]],
      'Q_rectangle':[[0,48],[0,60]],'Q_coefficients':'all complex',
      'order':'lexicographic exponent pairs, then coefficient_order','total':TOTAL}

def decode(k):
    if not 0<=k<TOTAL: raise ValueError('case ID out of range')
    pair,sign=divmod(k,4)
    i=bisect.bisect_right(STARTS,pair)-1
    j=i+1+pair-STARTS[i]
    c,d=SPEC['coefficient_order'][sign]
    return [[1,0,1],[32,40,1],[*LOWER[i],c],[*LOWER[j],d]]

def encode(p):
    if p[:2]!=SPEC['fixed_P']: raise ValueError('wrong fixed component')
    i=LOWER.index(tuple(p[2][:2])); j=LOWER.index(tuple(p[3][:2]))
    if i>=j: raise ValueError('noncanonical lower pair')
    sign=SPEC['coefficient_order'].index([p[2][2],p[3][2]])
    return 4*(STARTS[i]+j-i-1)+sign

def verify(record):
    if record['status']!='excluded': return False
    p=record['p']; functional={}
    for i,j,v in record['certificate']:
        if (i,j) in functional: raise ValueError('duplicate functional exponent')
        functional[i,j]=F(v)
    if functional.get((0,0))!=1: raise ValueError('wrong normalization')
    adjoint={}
    for (e,f),weight in functional.items():
        for r,s,c in p:
            i,j=e-r+1,f-s+1
            if 0<=i<=48 and 0<=j<=60:
                adjoint[i,j]=adjoint.get((i,j),0)+weight*c*(r*j-s*i)
    if any(adjoint.values()): raise ValueError('invalid exclusion certificate')
    return True

def intervals(ids):
    out=[]
    for k in sorted(set(ids)):
        if out and out[-1][1]+1==k: out[-1][1]=k
        else: out.append([k,k])
    return out

def expand(ranges):
    return {k for a,b in ranges for k in range(a,b+1)}

def ingest(path,ledger):
    raw=path.read_bytes()
    if path.name.endswith('.jsonl.gz'):
        records=[json.loads(line) for line in gzip.decompress(raw).splitlines()]
    else: records=json.loads(gzip.decompress(raw))['cases']
    ids=expand(ledger['verified_excluded_intervals'])
    unresolved=expand(ledger['unresolved_intervals'])
    incoming=set()
    for record in records:
        k=encode(record['p'])
        if 'id' in record and record['id']!=k: raise ValueError('ID/content mismatch')
        if decode(k)!=record['p']: raise ValueError('noncanonical record')
        if k in incoming: raise ValueError('duplicate case in input')
        incoming.add(k)
        if verify(record): ids.add(k); unresolved.discard(k)
        elif record['status']=='unresolved':
            if k not in ids: unresolved.add(k)
        else: raise ValueError('candidate or unknown status requires direct mathematical review')
    ledger['verified_excluded_intervals']=intervals(ids)
    ledger['unresolved_intervals']=intervals(unresolved)
    ledger['verified_excluded_count']=len(ids)
    ledger['unresolved_count']=len(unresolved)
    ledger['not_yet_verified_count']=TOTAL-len(ids)
    entry={'sha256':hashlib.sha256(raw).hexdigest(),'records':len(records),'path':str(path)}
    if not any(x['sha256']==entry['sha256'] for x in ledger['evidence']): ledger['evidence'].append(entry)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--ingest',type=Path)
    parser.add_argument('--query',type=int)
    args=parser.parse_args()
    target=HERE/'target-two-interior-v1.json'
    data=json.loads(target.read_text()) if target.exists() else {
        'domain':SPEC,'verified_excluded_intervals':[],'unresolved_intervals':[],
        'verified_excluded_count':0,'unresolved_count':0,'not_yet_verified_count':TOTAL,'evidence':[]}
    if data['domain']!=SPEC: raise ValueError('domain definition changed')
    if args.ingest:
        ingest(args.ingest,data)
        temporary=target.with_suffix('.tmp')
        temporary.write_text(json.dumps(data,indent=2)+'\n')
        temporary.replace(target)
    if args.query is not None:
        status='not independently verified'
        if any(a<=args.query<=b for a,b in data['verified_excluded_intervals']): status='verified excluded in stated Q rectangle'
        elif any(a<=args.query<=b for a,b in data['unresolved_intervals']): status='unresolved'
        p=decode(args.query)
        xdegree=max((r for r,s,c in p if s==0),default=0)
        ydegree=max((s for r,s,c in p if r==0),default=0)
        reason='quoted line theorem: any Keller mate would give an automorphism'
        if xdegree>=2 and ydegree>=2:
            reason='proved axis critical point: no polynomial Keller mate at any degree'
        print(json.dumps({'id':args.query,'p':p,'finite_certificate_status':status,
                          'counterexample_status':'excluded by reviewed family proof',
                          'reason':reason,'proof':'strategy/axis-residual.md'}))
    else: print(json.dumps({k:v for k,v in data.items() if k.endswith('count')},indent=2))

if __name__=='__main__':main()
