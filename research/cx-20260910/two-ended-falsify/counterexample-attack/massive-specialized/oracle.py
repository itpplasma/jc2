"""Independent binomial-product behavioral oracle; no kernel recurrence reused."""
import argparse,json,subprocess,hashlib,random
from pathlib import Path
PRIME=65521
SECTORS=((5,9),(5,11),(7,9),(7,11))
HIGH=9**6
CELLS=HIGH*33*17
HS=(1,2,4,5,6,7,8,0)
def decode(cell):
    high=cell%HIGH;c=[]
    for _ in range(6):c.append(high%9-4);high//=9
    low=cell//HIGH
    return c,low%33-16,low//33-8
def mul(a,b,K):
    out=[0]*(min(len(a)+len(b)-1,K+1))
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:K-i+1]):
                if y:out[i+j]=(out[i+j]+x*y)%PRIME
    return out
def base(alpha,beta,a,b,cell):
    c,sx,sy=decode(cell);K=6*beta
    d=[0]*(beta+1);d[0]=1;d[alpha]=b%PRIME;d[beta]=a%PRIME
    f=[1]
    for _ in range(6):f=mul(f,d,K)
    for i,v in enumerate(c):f[i+2]=(f[i+2]+v)%PRIME
    f[K]=(f[K]+sx)%PRIME;f[K-1]=(f[K-1]+sy)%PRIME
    return f
def binomial_power(f,exponent,K):
    g=f[:];g[0]=0
    minimum=next((i for i,v in enumerate(g) if v),K+1)
    result=[0]*(K+1);result[0]=1;power=[1];choose=1
    for r in range(1,K//minimum+1):
        power=mul(power,g,K)
        choose=choose*(exponent-r+1)*pow(r,-1,PRIME)%PRIME
        for i,v in enumerate(power):result[i]=(result[i]+choose*v)%PRIME
    return result
def matrix(alpha,beta,a,b,cell):
    f=base(alpha,beta,a,b,cell);out=[[0]*8 for _ in range(beta-1)]
    for col,h in enumerate(HS):
        k0=beta*(9-h)
        v=binomial_power(f,(9-h)*pow(6,-1,PRIME)%PRIME,k0+beta-1)
        for l in range(1,beta):out[l-1][col]=v[k0+l]
    return out
def independent_rank(m):
    # Column-space elimination differs from the row-oriented production kernel.
    columns=[list(v) for v in zip(*m)];basis={}
    for col in columns:
        for pivot,b in sorted(basis.items()):
            factor=col[pivot]
            col=[(x-factor*y)%PRIME for x,y in zip(col,b)]
        pivot=next((i for i,v in enumerate(col) if v),None)
        if pivot is not None:
            iv=pow(col[pivot],-1,PRIME);basis[pivot]=[v*iv%PRIME for v in col]
    return len(basis)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('kernel');ap.add_argument('--output');args=ap.parse_args()
    rng=random.Random(20260910);checks=0
    for alpha,beta in SECTORS:
        for a,b in ((-1,-1),(1,1)):
            for cell in (0,rng.randrange(CELLS)):
                run=subprocess.run([args.kernel,str(alpha),str(beta),str(a),str(b),str(cell),str(cell+1),'dump'],capture_output=True,text=True,check=True)
                got=next(json.loads(line) for line in run.stdout.splitlines() if 'matrix' in line)
                expected=matrix(alpha,beta,a,b,cell)
                assert got['matrix']==expected,(alpha,beta,cell)
                assert got['rank']==independent_rank(expected)
                corrupt=[row[:] for row in got['matrix']];corrupt[0][0]=(corrupt[0][0]+1)%PRIME
                assert corrupt!=expected
                checks+=3
        # Positive tail-consistency control P=D^6: nu0 gives B=D^9, all tails zero.
        zero_high=sum(4*9**i for i in range(6));cell=zero_high+HIGH*(16+33*8)
        expected=matrix(alpha,beta,1,1,cell)
        assert all(row[-1]==0 for row in expected)
        run=subprocess.run([args.kernel,str(alpha),str(beta),'1','1',str(cell),str(cell+1),'dump'],capture_output=True,text=True,check=True)
        got=next(json.loads(line) for line in run.stdout.splitlines() if 'matrix' in line)
        assert got['rank']<8 and got['matrix']==expected;checks+=2
    out={'status':'PASS','checks':checks,'method':'independent formal binomial products modulo 65521 and column elimination','positive_control':'P=D^6, B=D^9','corruption_control':'one changed tail-matrix entry rejected in each sampled matrix','sample_scope':'16 production matrices across all 4 sectors plus 4 exact power controls','kernel_binary_sha256':hashlib.sha256(Path(args.kernel).read_bytes()).hexdigest(),'kernel_source_sha256':hashlib.sha256(Path(__file__).with_name('kernel.cpp').read_bytes()).hexdigest()}
    print(json.dumps(out,indent=2))
    if args.output:Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
