"""Independent exact Fraction-series/full-determinant finite-field controls."""
import argparse,json,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent;parent=here.parent.parent
sys.path.insert(0,str(parent))
import exact_intersection as ex

def det(a,p):
    a=[r[:] for r in a];ans=1
    for j in range(len(a)):
        i=next((i for i in range(j,len(a)) if a[i][j]),None)
        if i is None:return 0
        if i!=j:a[i],a[j]=a[j],a[i];ans=-ans
        v=a[j][j];ans=ans*v%p
        for i in range(j+1,len(a)):
            v=a[i][j]*pow(a[j][j],-1,p)%p
            for k in range(j,len(a)):a[i][k]=(a[i][k]-v*a[j][k])%p
    return ans%p

def interpolate(v,p):
    out=[0]*5
    for i,value in enumerate(v):
        a=[1];den=1
        for j in range(5):
            if i==j:continue
            b=[0]*(len(a)+1)
            for k,c in enumerate(a):b[k]=(b[k]-j*c)%p;b[k+1]=(b[k+1]+c)%p
            a=b;den=den*(i-j)%p
        for k,c in enumerate(a):out[k]=(out[k]+value*c*pow(den,-1,p))%p
    return out

def syl(f,g,p,df=4,dg=4):
    rows=[]
    for i in range(dg):rows.append([0]*i+f[:df+1][::-1]+[0]*(dg-1-i))
    for i in range(df):rows.append([0]*i+g[:dg+1][::-1]+[0]*(df-1-i))
    return det(rows,p)

def proportional(f,g,p):
    pivot=next((i for i,v in enumerate(f) if v),None)
    if pivot is None:return not any(g)
    return g[pivot]!=0 and all(f[i]*g[pivot]%p==g[i]*f[pivot]%p for i in range(5))

def check(prime,kernel):
    assert all(prime%i for i in range(2,int(prime**.5)+1))
    checks=1;rows=[]
    for config in range(16):
        sector,sign=divmod(config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a=-1 if sign<2 else 1;b=-1 if sign%2==0 else 1
        for high in ([0]*6,[1,2,0,0,0,0],[0,0,0,0,3,5],[1,-2,3,-4,5,-6]):
            rr=list(range(1,beta+2));m0=ex.fm(alpha,beta,a,b,high,0,rr);m1=ex.fm(alpha,beta,a,b,high,1,rr)
            modq=lambda q:int(q.numerator)*pow(int(q.denominator),-1,prime)%prime
            m0=[[modq(q) for q in r] for r in m0];m1=[[modq(q) for q in r] for r in m1]
            polys=[]
            for ix in (list(range(8)),list(range(7))+[beta]):
                values=[det([[(m0[i][j]+sy*(m1[i][j]-m0[i][j]))%prime for j in range(8)] for i in ix],prime) for sy in range(5)]
                polys.append(interpolate(values,prime))
            got=json.loads(subprocess.check_output([str(kernel),'eval',str(config),*map(str,high)],text=True))
            assert proportional(polys[0],got['first'],prime),(config,high,'first');checks+=1
            assert proportional(polys[1],got['second'],prime),(config,high,'second');checks+=1
            expected_nonzero=bool(syl(*polys,prime,3 if beta==11 else 4,4))
            if beta==11:assert polys[0][4]==0;checks+=1
            assert (got['code']==0)==expected_nonzero,(config,high,got);checks+=1
            if not any(high):assert got['code']==2;checks+=1
            rows.append({'config':config,'high':high,'code':got['code']})
    return {'status':'PASS','prime':prime,'checks':checks,'controls':rows,'oracle':'Fraction generalized-binomial series, full 8x8 determinants at sy=0..4, independent interpolation and fixed-degree Sylvester determinant'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--kernel',type=Path);args=ap.parse_args();print(json.dumps(check(args.prime,args.kernel or here/'build'/str(args.prime)/'planes')))
