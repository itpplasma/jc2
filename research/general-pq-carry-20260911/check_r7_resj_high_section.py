#!/usr/bin/env python3
"""Exact all-d high-coordinate section theorem and independent finite oracles.
Prediction: length 10 for every d>=10, NOT d=9; C_8 has length13/top20.
No Groebner basis. Every symbolic coefficient is reconstructed from E;
two signs of sqrt(3d), including split d=12,27, are tested separately.
"""
import json,signal,time
import sympy as s
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
import check_r7_resj_hilbert_betti as h

def symbolic():
    w=s.Symbol('w');z=s.Symbol('z');D=QQ.frac_field(w)
    R,T,y,u,v,c=ring('T,y,u,v,c',D)
    d=D.from_sympy(w*w/3);lam=D.from_sympy(3/(4*(3-2*w)));k=6-8*d
    q=T+u*y**3+v*y**2+c;Q2=q*q;Q3=Q2*q;Q4=Q2*Q2;A=lam*T*T
    def residual(A,mu1=R.zero):
        DA=d*T*A.diff(T)+y*A.diff(y)
        return 6*A*A-4*A*DA-3*A*Q2+3*c*A*q+D(3)*Q4/8-D(3)*c*Q3/4-3*mu1*y*y*q
    data=[('u',d-3,T*y**3*u,(3,3,1,0,0)),('v',d-2,T*y**2*v,(3,2,0,1,0)),('c',d,T*c,(3,0,0,0,1)),('uu',2*d-6,u*u*y**6,(2,6,2,0,0)),('uv',2*d-5,u*v*y**5,(2,5,1,1,0)),('vv',2*d-4,v*v*y**4,(2,4,0,2,0)),('uc',2*d-3,u*c*y**3,(2,3,1,0,1)),('vc',2*d-2,v*c*y**2,(2,2,0,1,1))]
    aa={}
    for name,r,mon,row in data:
        pivot=(2*k+4*r)*lam-3;assert pivot
        aa[name]=-residual(A).get(row,D.zero)/pivot;A+=aa[name]*mon
        assert not residual(A).get(row,D.zero)
    A-=c*c/4;mu1=-aa['vc']*v*c*c/3;E=residual(A,mu1)
    U=c*q/4;DA=d*T*A.diff(T)+y*A.diff(y)
    assert E==6*(A-Q2/4+U)**2-4*A*DA-6*U*U-3*mu1*y*y*q
    keys={'eta':(2,0,0,0,2),'u3':(1,9,3,0,0),'u2v':(1,8,2,1,0),'uv2':(1,7,1,2,0),'v3':(1,6,0,3,0),'u2c':(1,6,2,0,1),'uvc':(1,5,1,1,1),'v2c':(1,4,0,2,1)}
    assert all(m[0]<=2 for m in E)
    assert {m for m in E if m[0]==2}=={keys['eta']}
    assert {m for m in E if m[0]==1 and m[-1]<2}=={keys[n] for n in keys if n!='eta'}
    assert all(sum(m[2:])==4 and m[1]<=12 for m in E if m[0]==0)
    out={}
    for name,key in keys.items():
        f=s.cancel(E[key].as_expr());num,den=s.fraction(f);cert=[]
        for a in [num,den]:
            for substitute in [z+5,-z-5]:
                pp=s.Poly(a.subs(w,substitute),z);cc=pp.all_coeffs()
                assert pp.nth(0)!=0
                assert all(x>=0 for x in cc) or all(x<=0 for x in cc)
                cert.append([str(x) for x in cc])
        out[name]={'coefficient':str(s.factor(f)),'shifted_sign_certificates':cert}
    print('PASS exact symbolic residual shape, original-square oracle, 32 sign certificates')
    t,Z=s.symbols('t Z')
    H=1+Z*(t**-3+t**-2+1)+Z**2*sum(t**-j for j in range(2,7))+Z**3*t**-6
    B1=Z**2+Z**3*sum(t**-j for j in range(4,10))
    B2=Z**4*(sum(t**-j for j in [4,5,6,8,9,10,11])+2*t**-7)
    B3=Z**5*(t**-10+t**-7)+Z**6*t**-11
    assert s.expand(H*(1-Z*t**-3)*(1-Z*t**-2)*(1-Z)-(1-B1+B2-B3))==0
    def nf(a,b,c):
        if c>=2 or a>=3 or (a>=2 and b>=1) or (a>=1 and b>=2) or (a>=1 and b>=1 and c>=1) or (b>=2 and c>=1):return {}
        if b>=3:
            ans=nf(a+2,b-3,c+1);return {m:-v for m,v in ans.items()}
        return {(a,b,c):1}
    assert all(not nf(a,b,4-a-b) for a in range(5) for b in range(5-a))
    basis=[(a,b,c) for n in range(4) for a in range(n+1) for b in range(n-a+1) for c in [n-a-b] if nf(a,b,c)=={(a,b,c):1}]
    assert len(basis)==10
    soc=[m for m in basis if all(not nf(*(m[j]+(i==j) for j in range(3))) for i in range(3))]
    assert set(soc)=={(1,1,0),(0,1,1),(2,0,1)}
    print('PASS universal normal-form basis, socle, and all-d Betti numerator')
    return out

def section(d,root=0):
    q=h.Quot(d,0,root=root,support=(d-3,d-2));h.oracle(q)
    H=[];zeros=0;T=0
    while zeros<d:
        value=len(q.space(T)[3]);H.append(value);zeros=zeros+1 if not value else 0;T+=1
        assert T<8*d+1
    H=H[:-d];q.zero_bound=len(H)-1
    if d>=10:
        exps=[0,d-3,d-2,d,2*d-6,2*d-5,2*d-4,2*d-3,2*d-2,3*d-6]
        target=[exps.count(T) for T in range(3*d-5)]
        assert H==target and not q.b
        u,v,c=q.X;f=q.F[d-6];theta=f[(2,0,1)]/f[(0,3,0)]
        for g in [c*c,u**3,u*u*v,u*v*v,u*v*c,v*v*c,v**3+theta*u*u*c]:
            deg=sum(a*b for a,b in zip(next(iter(g)),q.W));assert not q.reduce(deg,g)
    else:
        assert (sum(H),len(H)-1)=={5:(30,15),6:(21,18),7:(15,17),8:(13,20),9:(11,21)}[d]
    if d==8:assert [i for i,v in enumerate(H) if v]==[0,5,6,8,10,11,12,13,14,15,16,18,20] and max(H)==1
    return {'d':d,'root':root,'H':H,'colength':sum(H),'top_weight':len(H)-1}

def main():
    import argparse
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output');a=ap.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('55-second cap')));signal.alarm(55)
    start=time.time();coeff=symbolic()
    results=[section(d,root) for d in [5,6,7,8,9,10,11,12,27] for root in [0,1]]
    print('PASS 18 exact section/original-square replays, including d=7,8,9 and split d=12,27')
    out={'status':'EXACT characteristic zero; uniform high-section theorem','coefficients':coeff,'sections':results,'seconds':time.time()-start}
    if a.output:open(a.output,'w').write(json.dumps(out,indent=2)+'\n')
    print('PASS',round(out['seconds'],3),'seconds; no claim of uniform full A_d finite colength')
if __name__=='__main__':main()
