"""Exact exhaustive finite-family search; no floating point or modular rejection."""
import gzip
import json
import time
from itertools import combinations, product
from flint import fmpq as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUPPORT = [(i,j) for i in range(10) for j in range(19) if i or j]

def equations(p):
    rows = {(0,0): {}}
    for k,(i,j) in enumerate(SUPPORT):
        for (r,s),c in p.items():
            v = c*(r*j-s*i)
            if v:
                row = rows.setdefault((r+i-1,s+j-1), {})
                row[k] = row.get(k,0)+v
    return {e:{k:F(v) for k,v in row.items() if v} for e,row in rows.items()}

def add_scaled(a,b,c):
    for k,v in b.items():
        w = a.get(k,0)+c*v
        if w: a[k]=w
        else: a.pop(k,None)

def solve(p):
    eq = equations(p)
    pivots = {}
    # Sparse rows first substantially reduce fill; exact row provenance retained.
    for e,row in sorted(eq.items(), key=lambda item:(len(item[1]),item[0])):
        row=dict(row)
        rhs=F(e==(0,0))
        cert={e:F(1)}
        while row:
            k=min(row)
            if k not in pivots:
                v=row[k]
                pivots[k]=({i:w/v for i,w in row.items()},rhs/v,
                           {i:w/v for i,w in cert.items()})
                break
            old,b,oldcert=pivots[k]
            v=row[k]
            add_scaled(row,old,-v)
            rhs-=v*b
            add_scaled(cert,oldcert,-v)
        else:
            if rhs:
                cert={e:v/rhs for e,v in cert.items()}
                return {'status':'excluded','certificate':[[*e,str(v)] for e,v in sorted(cert.items())]}
    sol={}
    for k,(row,rhs,_) in sorted(pivots.items(),reverse=True):
        sol[k]=rhs-sum(v*sol.get(i,0) for i,v in row.items() if i!=k)
    return {'status':'candidate','q':[[*SUPPORT[k],str(v)] for k,v in sol.items() if v]}

def cases():
    yield {'name':'baseline','p':[[1,0,1],[6,12,1]]}
    for r in range(7):
        for s in range(13):
            if (r,s) in [(0,0),(1,0),(6,12)]: continue
            for c in [-2,-1,1,2]:
                yield {'name':f'r{r}s{s}c{c}','p':[[1,0,1],[6,12,1],[r,s,c]]}
    lower=[(r,s) for r in range(7) for s in range(13)
           if (r,s) not in [(0,0),(1,0),(6,12)]]
    for (r,s),(u,v) in combinations(lower,2):
        for c,d in product([-1,1],repeat=2):
            yield {'name':f'r{r}s{s}c{c}_r{u}s{v}c{d}',
                   'p':[[1,0,1],[6,12,1],[r,s,c],[u,v,d]]}

def main():
    start=time.monotonic()
    records=[]
    for case in cases():
        result=solve({(r,s):F(c) for r,s,c in case['p']})
        records.append(dict(case,**result))
    data={'family':'P=x+x^6*y^12 plus zero, one, or two distinct lower monomials',
          'bounds':{'r':[0,6],'s':[0,12],'c':[-2,-1,1,2],
                    'excluded_lower_exponents':[[0,0],[1,0],[6,12]],
                    'two_lower_coefficients':[-1,1],
                    'Q_rectangle':[[0,9],[0,18]],'Q_coefficients':'all complex'},
          'cases':records}
    with gzip.open(HERE/'certificates.json.gz','wt') as out: json.dump(data,out,sort_keys=True)
    summary={'cases':len(records),'excluded':sum(r['status']=='excluded' for r in records),
             'candidates':[r for r in records if r['status']=='candidate'],
             'seconds':round(time.monotonic()-start,3),
             'arithmetic':'python-flint 0.9.0 / FLINT exact rational arithmetic',
             'method':'sparse Gaussian elimination over Q with exact dual inconsistency certificates'}
    (HERE/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()
