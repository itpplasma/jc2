"""Independent binomial, Bareiss, and Lagrange oracle for pencil intersections."""
import argparse,array,json,hashlib,subprocess,tempfile
from pathlib import Path
from oracle import HIGH,base,binomial_power,PRIME
HS=(1,2,4,5,6,7,8,0)
def det(a):
    a=[list(row) for row in a];n=len(a);previous=1;sign=1
    for k in range(n-1):
        pivot=next((r for r in range(k,n) if a[r][k]),None)
        if pivot is None:return 0
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];sign=-sign
        value=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):a[i][j]=(a[i][j]*value-a[i][k]*a[k][j])//previous
            a[i][k]=0
        previous=value
    return sign*a[-1][-1]%PRIME

def mm(alpha,beta,a,b,high,y,rows):
    f=base(alpha,beta,a,b,high+HIGH*(16+33*(y+8)));out=[[0]*8 for _ in rows]
    for col,h in enumerate(HS):
        k0=beta*(9-h);v=binomial_power(f,(9-h)*pow(6,-1,PRIME)%PRIME,k0+max(rows))
        for i,l in enumerate(rows):out[i][col]=v[k0+l]
    return out

def interpolate(values):
    poly=[0]*5
    for x,value in enumerate(values):
        term=[1];den=1
        for other in range(5):
            if other==x:continue
            nxt=[0]*(len(term)+1)
            for j,v in enumerate(term):nxt[j]=(nxt[j]-other*v)%PRIME;nxt[j+1]=(nxt[j+1]+v)%PRIME
            term=nxt;den=den*(x-other)%PRIME
        scale=value*pow(den,-1,PRIME)%PRIME
        for j,v in enumerate(term):poly[j]=(poly[j]+scale*v)%PRIME
    return poly

def resultant(f,g,df,dg):
    mat=[[0]*(df+dg) for _ in range(df+dg)]
    for r in range(dg):mat[r][r:r+df+1]=list(reversed(f[:df+1]))
    for r in range(df):mat[dg+r][r:r+dg+1]=list(reversed(g[:dg+1]))
    return det(mat)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('kernel');args=ap.parse_args();checks=0
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'cert'
        for alpha,beta in ((5,9),(5,11),(7,9),(7,11)):
            for high in (0,265721,384729):
                ret=subprocess.run([args.kernel,str(alpha),str(beta),'1','1',str(high),str(high+1),str(path)],capture_output=True,text=True,check=True)
                actual=int.from_bytes(path.read_bytes(),'little')
                f=interpolate([det(mm(alpha,beta,1,1,high,y,list(range(1,9)))) for y in range(5)])
                g=interpolate([det(mm(alpha,beta,1,1,high,y,[1,2,3,4,5,6,7,beta+1])) for y in range(5)])
                expected=resultant(f,g,4 if beta==9 else 3,4)
                assert bool(expected)==bool(actual),(alpha,beta,high,actual,expected);checks+=1
                if beta==11:assert f[4]==0;checks+=1
                # Full interpolation is tested at an unused point.
                assert sum(v*pow(7,j,PRIME) for j,v in enumerate(g))%PRIME==det(mm(alpha,beta,1,1,high,7,[1,2,3,4,5,6,7,beta+1]));checks+=1
    result={'status':'PASS','checks':checks,'oracle':'formal binomial coefficients, exact integer Bareiss determinants, independent Lagrange interpolation, and fixed-degree Sylvester determinant','scope':'12 high vectors across all sectors; unused interpolation point check','source_sha256':hashlib.sha256(Path(__file__).with_name('intersection_kernel.cpp').read_bytes()).hexdigest()}
    Path(__file__).with_name('intersection-evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
