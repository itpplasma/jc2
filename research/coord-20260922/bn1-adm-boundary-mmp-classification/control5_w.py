# Path 2 (no Jacobian used): pushforward valuation w=F_*v_E on C[P,Q] for the
# section-5 control. Exact Fraction power series in t at fixed rational s
# (several s: a coefficient of lam-lam0-phi(z) that varies with s marks w).
from fractions import Fraction as Fr
N=14
def mul(a,b): 
    r=[Fr(0)]*N
    for i,ai in enumerate(a):
        if ai:
            for j in range(N-i): r[i+j]+=ai*b[j]
    return r
def add(a,b,c=1): return [ai+c*bi for ai,bi in zip(a,b)]
def inv(a):
    r=[Fr(0)]*N; r[0]=1/a[0]
    for n in range(1,N): r[n]=-sum(a[k]*r[n-k] for k in range(1,n+1))/a[0]
    return r
def mono(c,k): r=[Fr(0)]*N; r[k]=Fr(c); return r
def run(sv):
    B=add(mono(1,0),mono(sv,1)); Binv=inv(B); B3=mul(B,mul(B,B))
    sig=add(mul(mono(-sv,0),B),mul(mono(sv*sv,0),B3))
    p=add(mul(sig,sig),mul(mono(1,5),Binv),-1)
    q=add(add(mul(sig,mul(sig,sig)),mul(mono(1,2),sig)),mono(Fr(-3,2),4))
    qi=inv(q); z=mul(mono(1,1),mul(p,qi)); lam=mul(mul(p,mul(p,p)),mul(qi,qi))
    return z,lam
svals=[Fr(3,7),Fr(-5,11),Fr(13,4)]
data=[run(v) for v in svals]
print('z order-1 coeff',[d[0][1] for d in data],'z0',[d[0][0] for d in data])
lam0=[d[1][0] for d in data]; print('lam0',lam0)
rests=[add(d[1],mono(l,0),-1) for d,l in zip(data,lam0)]
zp=[[mono(1,0)] for _ in data]
for i,d in enumerate(data):
    for k in range(1,N): zp[i].append(mul(zp[i][-1],d[0]))
phi=[]
for step in range(1,N-2):
    k=next(j for j in range(N) if rests[0][j]!=0)
    ks=[next(j for j in range(N) if r[j]!=0) for r in rests]
    rat=[r[k]/zp[i][k][k] for i,r in enumerate(rests)]
    print('order',ks,'coef/z^k',rat)
    if len(set(rat))>1 or len(set(ks))>1:
        print('w(lam-lam0-phi)=',k,' phi=',phi); break
    phi.append((k,rat[0]))
    rests=[add(r,zp[i][k],-rat[0]) for i,r in enumerate(rests)]
