"""Replay saved certificates; independent binomial and corruption controls."""
import argparse
import copy
from fractions import Fraction
import json
from pathlib import Path
import mine
from flint import nmod_poly as NP

def replay(cert):
    source=Path(cert['source'])
    assert mine.digest(source)==cert['source_sha256']
    data=json.loads(source.read_text());factor=data['factors'][cert['factor_index']]
    assert cert['configuration']==[data[k] for k in ('alpha','beta','a','b')]
    p=cert['prime']
    assert p>1000 and all(p%d for d in range(2,mine.math.isqrt(p)+1))
    assert factor['remaining_common_degree']==1 and not mine.highzero(data,factor)
    q,y,f,matrix=mine.ft.make_matrix(data,factor,cert['prime']);p=q.modulus()
    rr=cert['rows'];assert len(rr)==len(set(rr))==13
    assert min(rr)>=1 and max(rr)<=len(matrix)
    M=[matrix[r-1] for r in rr]
    inv=[[NP(v,p) for v in row] for row in cert['inverse']]
    assert len(inv)==13 and all(len(row)==13 for row in inv)
    for i in range(13):
        for j in range(13):
            total=NP([],p)
            for k in range(13):total=(total+M[i][k]*inv[k][j])%q
            assert total==NP([int(i==j)],p)
    determinant=NP(cert['determinant'],p)
    assert determinant*NP(cert['bezout_u'],p)+q*NP(cert['bezout_v'],p)==NP([1],p)
    return q,f,matrix,data

def binomial(f,e,K,q):
    """Independent truncated sum binom(e,k)*(f-1)^k, not recurrence."""
    p=q.modulus();zero=NP([],p);one=NP([1],p)
    if K<0:return []
    terms=[(j,v) for j,v in enumerate(f) if j and v]
    answer=[zero]*(K+1);power={0:one};weight=1
    for k in range(K+1):
        for j,v in power.items():answer[j]=(answer[j]+weight*v)%q
        nxt={}
        for i,v in power.items():
            for j,w in terms:
                if i+j<=K:nxt[i+j]=(nxt.get(i+j,zero)+v*w)%q
        power={j:v for j,v in nxt.items() if v}
        if not power:break
        weight=weight*(e-k)*pow(k+1,-1,p)%p
    return answer

def main():
    ap=argparse.ArgumentParser();ap.add_argument('report',type=Path);args=ap.parse_args()
    report=json.loads(args.report.read_text())
    assert report['miner_sha256']==mine.digest(mine.__file__)
    assert report['matrix_compiler_sha256']==mine.digest(mine.ft.__file__)
    assert not (set(map(tuple,report['training_configurations'])) & set(map(tuple,report['heldout_configurations'])))
    checked=coefficients=0;first=None
    for cert in report.get('certificates',[]):
        if cert['status']!='EXACT_GOOD_PRIME_UNIT_MINOR_REPLAYED':continue
        assert cert['configuration'] in report[cert['split']+'_configurations']
        q,f,matrix,data=replay(cert);checked+=1
        if first is None:first=cert
        for h in (12,13,14):
            offset=data['beta']*(9-h);K=offset+max(cert['rows'])
            exp=(9-h)*pow(6,-1,q.modulus())%q.modulus()
            values=binomial(f,exp,K,q)
            column=mine.ft.HS.index(h)
            for row in cert['rows']:
                expected=values[offset+row] if offset+row>=0 else NP([],q.modulus())
                assert matrix[row-1][column]==expected;coefficients+=1
    assert first is not None
    broken=copy.deepcopy(first)
    if not broken['inverse'][0][0]:broken['inverse'][0][0]=[0]
    broken['inverse'][0][0][0]=(broken['inverse'][0][0][0]+1)%broken['prime']
    try:replay(broken)
    except AssertionError:pass
    else:raise AssertionError('corrupted inverse was accepted')
    # An actually singular 13-column matrix must never yield an exclusion.
    q=NP([1,0,1],65521)
    fake={'q':q,'configuration':(5,9,1,1),'matrix':[[NP([],65521)]*13 for _ in range(13)]}
    assert mine.certificate(fake,mine.canonical([(0,i) for i in range(1,14)]))['status']=='UNRESOLVED_NONUNIT_PIVOT'
    print(json.dumps({'status':'PASS','exact_inverse_certificates':checked,
                      'independent_negative_power_coefficients':coefficients,
                      'corrupt_inverse_rejected':True,'singular_matrix_not_excluded':True}))

if __name__=='__main__':main()
