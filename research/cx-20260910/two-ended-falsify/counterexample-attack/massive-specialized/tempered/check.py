"""Independent Fraction-series/rank oracle against C++ modular pilot."""
import argparse,json,subprocess,sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exact import ex,solve
P=65521

def rank(a):
    a=[r[:] for r in a];r=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][col]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];v=a[r][col];a[r]=[x/v for x in a[r]]
        for i in range(r+1,len(a)):
            v=a[i][col]
            a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def equivalent(a,b):
    a=[int(v)%P for v in a]+[0]*(5-len(a));b=b+[0]*(5-len(b))
    i=next((i for i,v in enumerate(a) if v),None)
    if i is None:return all(v==0 for v in b)
    return b[i]!=0 and all(a[j]*b[i]%P==b[j]*a[i]%P for j in range(5))

def check(kernel):
    checks=0;records=[]
    for alpha,beta in ((5,9),(5,11),(7,9),(7,11)):
        for values,expected in ((['0']*6,'EXACT_RANK_CHART_UNRESOLVED'),(['1/2','1/3','1/5','1/7','1/11','1/13'],'EXACT_ALL_COMPLEX_LOW_EXCLUSION')):
            rational=solve(alpha,beta,1,1,values)
            got=json.loads(subprocess.check_output([str(kernel),'eval',str(alpha),str(beta),'1','1',*values],text=True))
            assert rational['status']==expected,(alpha,beta,rational);checks+=1
            for which in ('first','second'):
                assert equivalent(rational[which],got[which]),(alpha,beta,which);checks+=1
            for sy in (0,1):
                exact_rank=rank(ex.fm(alpha,beta,1,1,[Q(v) for v in values],sy,list(range(1,beta+2))))
                assert exact_rank==got[f'rank_sy{sy}'];checks+=1
            expected_degree=len(rational['gcd'])-1
            assert got['gcd_degree']==expected_degree;checks+=1
            records.append({'alpha':alpha,'beta':beta,'high':values,'status':expected,'modular_score':got})
    values=['3','-2','4','0','-4','-4']
    got=json.loads(subprocess.check_output([str(kernel),'eval','7','11','1','-1',*values],text=True))
    assert got['gcd_degree']==1;checks+=1
    rational=solve(7,11,1,-1,values)
    assert rational['status']=='EXACT_ALL_COMPLEX_LOW_EXCLUSION';checks+=1
    records.append({'alpha':7,'beta':11,'a':1,'b':-1,'high':values,'status':'KNOWN_MODULAR_ARTIFACT_EXACTLY_EXCLUDED','source':'intersection-returned/acluster/14/modular-common-roots.jsonl high3589','modular_score':got})
    return {'status':'PASS','checks':checks,'controls':records,'oracle':'independent Fraction generalized-binomial recurrence, Gaussian rank, primitive integer gcd'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--kernel',type=Path,default=Path(__file__).resolve().parent/'build/tempered');args=ap.parse_args();print(json.dumps(check(args.kernel)))
