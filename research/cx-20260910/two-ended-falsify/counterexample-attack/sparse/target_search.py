"""Degree (72,108) sparse search, with exact gradient-zero pruning."""
import gzip
import json
import time
from pathlib import Path
from flint import fmpq as F
import search

HERE=Path(__file__).resolve().parent
A,B=32,40
search.SUPPORT=[(i,j) for i in range(49) for j in range(61) if i or j]

def main():
    start=time.monotonic()
    records=[]
    cases=[('baseline',None,None,None)]
    cases.extend((f'r{r}s{s}c{c}',r,s,c) for r in range(A+1) for s in range(B+1)
                 if (r,s) not in [(0,0),(1,0),(A,B)] for c in [-2,-1,1,2])
    for name,r,s,c in cases:
        p=[[1,0,1],[A,B,1]]
        if c is not None: p.append([r,s,c])
        determinant=None if c is None else (A-1)*s-B*(r-1)
        denominator=None if c is None else r*B-s*A
        if c is not None and s and determinant and denominator:
            # x^(A-1)y^B=u, x^(r-1)y^s=v has a C* solution since det !=0.
            u,v=F(s,denominator),F(-B,c*denominator)
            assert 1+A*u+c*r*v==0 and B*u+c*s*v==0
            result={'status':'excluded','method':'torus_critical_point',
                    'u':str(u),'v':str(v),'exponent_determinant':determinant}
        elif c is not None and s==0 and r>=2:
            result={'status':'excluded','method':'axis_critical_point',
                    'equation':f'x^{r-1}={F(-1,c*r)}; y=0'}
        else:
            result=search.solve({(i,j):F(v) for i,j,v in p})
            result['method']='exact_linear_solve'
        records.append({'name':name,'p':p,**result})
    with gzip.open(HERE/'target-certificates.json.gz','wt') as out:
        json.dump({'sector':[4,5,8,12],'Q_rectangle':[[0,48],[0,60]],
                   'cases':records},out,sort_keys=True)
    counts={method:sum(r['method']==method for r in records) for method in
            ['torus_critical_point','axis_critical_point','exact_linear_solve']}
    summary={'cases':len(records),'excluded':sum(r['status']=='excluded' for r in records),
             'candidates':[r for r in records if r['status']=='candidate'],
             'methods':counts,'seconds':round(time.monotonic()-start,3),
             'arithmetic':'python-flint 0.9.0 / FLINT exact rationals',
             'scope':'single lower monomial, all rectangle exponents, coefficient in {-2,-1,1,2}; arbitrary complex Q in rectangle'}
    (HERE/'target-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()
