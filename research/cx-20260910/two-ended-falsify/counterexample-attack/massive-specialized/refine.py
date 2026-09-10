"""Exact characteristic-zero refinement of a specialization cell.

Full high tails retain all twelve effective Magnus constants. A result at
z=1 remains a cell result; a consistent specialization is not a plane map.
"""
from fractions import Fraction as Q
import argparse,json
from oracle import decode
HS=(1,2,4,5,6,7,8,10,11,12,13,14)
def multiply(a,b,K):
    out=[0]*min(K+1,len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:K-i+1]):
                if y:out[i+j]+=x*y
    return out
def coefficients(alpha,beta,a,b,cell):
    c,sx,sy=decode(cell);n=6*beta
    d=[0]*(beta+1);d[0]=1;d[alpha]=b;d[beta]=a;f=[1]
    for _ in range(6):f=multiply(f,d,n)
    for r,v in enumerate(c):f[r+2]+=v
    f[n]+=sx;f[n-1]+=sy
    return f
def series(f,exponent,K):
    if K<0:return []
    values=[Q(1)]+[Q(0)]*K
    nonzero=[(j,Q(v)) for j,v in enumerate(f) if j and v]
    for k in range(1,K+1):
        values[k]=sum((((exponent+1)*j-k)*v*values[k-j] for j,v in nonzero if j<=k),Q(0))/k
    return values
def matrix(alpha,beta,a,b,cell,full=False):
    n=6*beta;m=9*beta;rows=n-2 if full else beta-1
    hs=HS if full else HS[:7];f=coefficients(alpha,beta,a,b,cell)
    out=[[Q(0)]*(len(hs)+1) for _ in range(rows)]
    for col,h in enumerate((*hs,0)):
        k0=m-beta*h;vals=series(f,Q(9-h,6),k0+rows)
        for l in range(1,rows+1):
            if k0+l>=0:out[l-1][col]=vals[k0+l]
    return out
def contradiction(m):
    """Return exact row functional with lambda*M_constants=0, lambda*b!=0."""
    basis={};nrows=len(m)
    for index,row0 in enumerate(m):
        row=row0[:];cert={index:Q(1)}
        for pivot,(b,bc) in sorted(basis.items()):
            factor=row[pivot]
            if factor:
                row=[x-factor*y for x,y in zip(row,b)]
                for j,v in bc.items():cert[j]=cert.get(j,Q(0))-factor*v
        pivot=next((j for j,v in enumerate(row) if v),None)
        if pivot is None:continue
        if pivot==len(row)-1:
            value=row[-1]
            return {'row_functional':{str(j):str(v/value) for j,v in cert.items() if v},'normalized_rhs':'1','rows':nrows,'unknowns':len(row)-1}
        value=row[pivot];basis[pivot]=([v/value for v in row],{j:v/value for j,v in cert.items() if v})
    return None
def verify(m,cert):
    values=[sum((Q(v)*m[int(i)][j] for i,v in cert['row_functional'].items()),Q(0)) for j in range(len(m[0]))]
    return values==[0]*(len(values)-1)+[1]
def refine(alpha,beta,a,b,cell):
    for full in (False,True):
        m=matrix(alpha,beta,a,b,cell,full);cert=contradiction(m)
        if cert:
            assert verify(m,cert)
            return {'status':'EXACT_CELL_EXCLUDED','cell':cell,'stage':'full_high_tail_z1' if full else 'early_tail_z1','certificate':cert}
    return {'status':'EXACT_Z1_SURVIVOR_CELL','cell':cell,'next':'Expand original coefficient tuples in this cell; joint z samples, full symbolic tail and Q descent remain required.'}
def main():
    ap=argparse.ArgumentParser()
    for key in ('alpha','beta','a','b','cell'):ap.add_argument(key,type=int)
    args=ap.parse_args();print(json.dumps(refine(**vars(args))))
if __name__=='__main__':main()
