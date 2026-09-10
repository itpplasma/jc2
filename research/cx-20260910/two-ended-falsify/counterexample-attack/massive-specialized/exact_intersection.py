"""Rational exact common-root solver, using primitive integer polynomial gcd."""
import argparse,itertools,json,math
from fractions import Fraction as Q
import refine
from oracle import decode

def trim(a):
    while a and not a[-1]:a.pop()
    return a

def primitive(a):
    a=trim(a)
    if not a:return []
    content=math.gcd(*a)
    if a[-1]<0:content=-content
    return [v//content for v in a]

def gcd(a,b):
    a=primitive(a);b=primitive(b)
    while b:
        r=a[:]
        while len(r)>=len(b):
            shift=len(r)-len(b);lead=r[-1];r=[v*b[-1] for v in r]
            for j,v in enumerate(b):r[j+shift]-=lead*v
            r=primitive(r)
        a,b=b,r
    return primitive(a)

def fm(alpha,beta,a,b,c,sy,rows):
    n=6*beta;d=[0]*(beta+1);d[0]=1;d[alpha]=b;d[beta]=a;f=[1]
    for _ in range(6):f=refine.multiply(f,d,n)
    for r,v in enumerate(c):f[r+2]+=v
    f[n-1]+=sy
    out=[[Q(0)]*8 for _ in rows]
    for col,h in enumerate((*refine.HS[:7],0)):
        k0=beta*(9-h);v=refine.series(f,Q(9-h,6),k0+max(rows))
        for i,l in enumerate(rows):out[i][col]=v[k0+l]
    return out

def pencil(m0,m1):
    mat=[]
    for i in range(8):mat.append([m0[i][j] for j in range(3,7)]+[m0[i][j] for j in (0,1,2,7)]+[m1[i][j]-m0[i][j] for j in (0,1,2,7)])
    rank=0
    for col in range(4):
        pivot=next((i for i in range(rank,8) if mat[i][col]),None)
        if pivot is None:continue
        mat[rank],mat[pivot]=mat[pivot],mat[rank];v=mat[rank][col];mat[rank]=[q/v for q in mat[rank]]
        for i in range(8):
            if i!=rank:
                v=mat[i][col]
                if v:mat[i]=[q-v*r for q,r in zip(mat[i],mat[rank])]
        rank+=1
    if rank!=4:return []
    r=[]
    for row in mat[4:]:
        scale=math.lcm(*(v.denominator for v in row[4:]));r.append(primitive([int(v*scale) for v in row[4:]]))
        r[-1]+= [0]*(8-len(r[-1]))
    out=[0]*5
    for perm in itertools.permutations(range(4)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4));term=[sign]
        for i,col in enumerate(perm):
            v,w=r[i][col],r[i][4+col];nxt=[0]*(len(term)+1)
            for j,u in enumerate(term):nxt[j]+=u*v;nxt[j+1]+=u*w
            term=nxt
        for j,v in enumerate(term):out[j]+=v
    return primitive(out)

def solve(alpha,beta,a,b,high):
    c=decode(high)[0];rows=list(range(1,beta+2));m0=fm(alpha,beta,a,b,c,0,rows);m1=fm(alpha,beta,a,b,c,1,rows)
    f=pencil(m0[:8],m1[:8]);indices=[0,1,2,3,4,5,6,beta]
    g=pencil([m0[i] for i in indices],[m1[i] for i in indices]);common=gcd(f,g)
    return {'high':high,'high_coefficients':c,'first':[str(v) for v in f],'second':[str(v) for v in g],'gcd':[str(v) for v in common],'status':'ALL_COMPLEX_LOW_EXCLUDED' if len(common)==1 else 'EXACT_COMMON_ROOT_SYSTEM'}
def main():
    ap=argparse.ArgumentParser()
    for name in ('alpha','beta','a','b','high'):ap.add_argument(name,type=int)
    print(json.dumps(solve(**vars(ap.parse_args()))),flush=True)
if __name__=='__main__':main()
