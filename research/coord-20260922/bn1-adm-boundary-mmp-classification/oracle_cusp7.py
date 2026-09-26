# Second behavioral test of k_E = 7 + v_E(J) on a source divisor defined
# independently: E = cusp-E7 in source (x,y): x=L z^-2, y=L z^-3, L=1+z^7*sg.
# Maps F_c=(x, y + c*x*g), g=x^3-y^2: J=1-2c*x*y (c=0: identity, Keller).
# v_E(J) by exact series; k_E by the Jacobian-free greedy phi of control5_w.
from fractions import Fraction as Fr
N=30; K=8   # series in z, shifted by z^K to hold poles down to z^-K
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
def order(a): return next(i for i,v in enumerate(a) if v!=0)
def run(sg,c):
    L=add(mono(1,0),mono(sg,7))
    # Laurent objects stored as (series, shift): value = series * z^-shift
    x=(L,2); y=(L,3)
    def M(a,b): return (mul(a[0],b[0]),a[1]+b[1])
    def A(a,b,cc=1):
        sh=max(a[1],b[1]); pa=[Fr(0)]*(sh-a[1])+a[0][:N-(sh-a[1])]
        pb=[Fr(0)]*(sh-b[1])+b[0][:N-(sh-b[1])]; r=add(pa,pb,cc)
        o=order(r); return (r[o:]+[Fr(0)]*o, sh-o)   # strip cancelled leading terms (loses o tail terms, kept small)
    g=A(M(x,M(x,x)),M(y,y),-1)
    Q=A(y,(mul(mono(c,0),M(x,g)[0]),M(x,g)[1]))
    P=x; J=A((mono(1,0),0),(mul(mono(2*c,0),M(x,y)[0]),M(x,y)[1]),-1)
    vJ=order(J[0])-J[1]
    z=(mul(P[0],inv(Q[0])),P[1]-Q[1]); lam=(mul(mul(P[0],mul(P[0],P[0])),inv(mul(Q[0],Q[0]))),3*P[1]-2*Q[1])
    assert z[1]==-1 and lam[1]==0
    zs=[Fr(0)]+z[0][:N-1]   # z-series as plain power series
    return vJ,zs,lam[0]
for c in [0,Fr(1),Fr(-3,5)]:
    datas=[run(sg,c) for sg in [Fr(2,3),Fr(-7,5),Fr(11,2)]]
    vJ=datas[0][0]; rests=[add(d[2],mono(d[2][0],0),-1) for d in datas]
    zp=[[mono(1,0)] for _ in datas]
    for i,d in enumerate(datas):
        for k in range(1,12): zp[i].append(mul(zp[i][-1],d[1]))
    for step in range(12):
        ks=[order(r) for r in rests]; k=ks[0]
        rat=[r[k]/zp[i][k][k] for i,r in enumerate(rests)]
        if len(set(rat))>1 or len(set(ks))>1: break
        rests=[add(r,zp[i][k],-rat[0]) for i,r in enumerate(rests)]
    print('c=',c,' v_E(J)=',vJ,' k_E=',k,' 7+v_E(J)=',7+vJ)
