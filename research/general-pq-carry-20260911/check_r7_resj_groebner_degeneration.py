#!/usr/bin/env python3
"""R7-8: exact support certificates and secondary-order probes.
Predictions before computation:
P1 Original-square coefficients equal the descending rows (d=4..8, both roots).
P2 Every row on the (q1,c) slice contains q1^e and q1^(e-d)c
   (d=4..30, both roots); this certifies the all-order row-only obstruction.
P3 d=4 five secondary orders reproduce lengths 66 and the note's staircases.
P4 c-first d=5 has powers (22,11,6,2), 54 generators and length 338.
P5 The two-layer, companion and determinant identities hold symbolically;
   finite colength of the entry ideal ALONE fails the hostile control.
P6 Increasing-degree ascending stabilization is obstructed by weight >=2d.
No characteristic-zero Groebner bases. Support nonvanishing lifts by nonzero
modular reduction; initial-ideal equalities in probes remain MODULAR.
Default under 50 seconds; --emit writes reproducible finite probe data.
"""
import sys,time,json,itertools,signal,argparse
from pathlib import Path
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import GF
from sympy.polys.groebnertools import groebner

def build(d,p=30071,root=None,active=None):
    if root is None:
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if not roots: raise ValueError('nonsplit prime')
        root=int(roots[0])
    lam=(3+2*root)*pow(12-16*d,-1,p)%p
    names=','.join([f'q{i}' for i in range(1,d-1)]+['c'])
    rr,*xs=ring(names,GF(p))
    c=xs[-1]; z=rr.zero
    Q=[rr.one]+[x if active is None or i+1 in active else z for i,x in enumerate(xs[:-1])]+[z,c]
    def conv(U,V,N):
        W=[z for _ in range(N+1)]
        for i,u in enumerate(U):
            if u:
                for j,v in enumerate(V[:N+1-i]):
                    if v: W[i+j]+=u*v
        return W
    Q2=conv(Q,Q,4*d);Q3=conv(Q2,Q,4*d);Q4=conv(Q2,Q2,4*d)
    k=6-8*d
    L=[rr(lam)]
    get=lambda U,i: U[i] if 0<=i<len(U) else z
    for r in range(1,2*d):
        h=(k+2*r)*sum((get(L,i)*get(L,r-i) for i in range(r+1)),z)
        h-=3*sum((L[i]*get(Q2,r-i) for i in range(len(L))),z)
        h+=3*c*sum((L[i]*get(Q,r-d-i) for i in range(len(L))),z)
        h+=Q4[r]*rr.domain(3)/rr.domain(8)-3*c*get(Q3,r-d)/4
        den=((2*k+4*r)*lam-3) if r<2*d-1 else (k*lam*2-3)*pow(2,-1,p)
        L.append(-h*rr.domain(pow(int(den)%p,-1,p)))
    b=L[-1]; a=L[-2];L.append(-c*c/4)
    L2=conv(L,L,4*d);LQ2=conv(L,Q2,4*d);LQ=conv(L,Q,4*d)
    E=[]
    for e in range(4*d+1):
        v=(k+2*e)*L2[e]-3*LQ2[e]+3*c*get(LQ,e-d)
        v-=2*b*get(L,e-2*d+1)
        v+=Q4[e]*rr.domain(3)/rr.domain(8)-3*c*get(Q3,e-d)/4
        v+=3*b*get(Q2,e-2*d+1)/2+c*a*get(Q,e-3*d+2)
        if e==4*d-3:v+=2*b*a
        E.append(v)
    assert all(not f for e,f in enumerate(E) if not 2*d<=e<=4*d-4)
    weights=list(range(1,d-1))+[d]
    rows=E[2*d:4*d-3]
    assert all(all(sum(x*y for x,y in zip(m,weights))==e for m in f) for e,f in zip(range(2*d,4*d-3),rows))
    return rr,xs,rows,b,L,root

def minkeys(gens):
    ans=[]
    for m in sorted(set(gens),key=lambda m:(sum(m),m)):
        if not any(all(a<=b for a,b in zip(v,m)) for v in ans):ans.append(m)
    return ans

def powers(ms):
    n=len(ms[0]);ans=[]
    for i in range(n):
        es=[m[i] for m in ms if m[i] and sum(m)==m[i]]
        ans.append(min(es) if es else None)
    return ans

def staircase(ms,weights):
    pp=powers(ms)
    if None in pp:return None
    # breadth-first order ideal, not exponential bounding box
    start=(0,)*len(pp);todo=[start];seen={start};out=[]
    for m in todo:
        if any(all(a<=b for a,b in zip(v,m)) for v in ms):continue
        out.append(m)
        for i in range(len(pp)):
            v=list(m);v[i]+=1;v=tuple(v)
            if v not in seen:seen.add(v);todo.append(v)
    hf={}
    for m in out:
        t=sum(a*b for a,b in zip(m,weights));hf[t]=hf.get(t,0)+1
    return len(out),max(hf),[hf.get(t,0) for t in range(max(hf)+1)]


def companion(rr,xs,fs,d):
    c=xs[-1];n=len(xs);zero=rr.zero
    eta=fs[0][(0,)*(n-1)+(2,)]
    phi=fs[0]/eta
    def cp(f,k):return rr.from_dict({m[:-1]+(0,):v for m,v in f.items() if m[-1]==k})
    h=cp(phi,0);ell=cp(phi,1)
    def rem(f):
        parts=[cp(f,k) for k in range(1+max((m[-1] for m in f),default=0))]
        while len(parts)>2:
            a=parts.pop();parts[-1]-=ell*a;parts[-2]-=h*a
        return (parts+[zero,zero])[:2]
    cols=[]
    for f in fs[1:]:
        sig,rho=rem(f);cols.append((sig,rho));cols.append((-h*rho,sig-ell*rho))
    return phi,h,ell,cols



def original_oracle(rr,xs,fs,b,L,d):
    # Separate nested polynomial ring; directly square/differentiate the
    # UNEXPANDED corrected equation, not the coefficient recurrence.
    ry,y=ring('y',rr.to_domain())
    q=y**d+sum((ry(x)*y**(d-i) for i,x in enumerate(xs[:-1],1)),ry.zero)+ry(xs[-1])
    A=sum((ry(a)*y**(2*d-i) for i,a in enumerate(L)),ry.zero)
    c=ry(xs[-1]);B=ry(b);a2=ry(L[2*d-2]);mu1=-c*a2/3;mu0=B*a2/3
    E=6*(A-q*q/4+c*q/4-B*y/6)**2-4*y*A*A.diff(y)
    E-=6*(c*q/4-B*y/6)**2
    E+=B*y*q*q-3*mu1*y*y*q+6*mu0*y**3
    return (all(E.get((4*d-i,),rr.zero)==f for i,f in zip(range(2*d,4*d-3),fs))
            and all(not a for (j,),a in E.items() if not 4<=j<=2*d))

PASS=0

def check(test,label):
    global PASS
    if not test: raise AssertionError('FAIL '+label)
    PASS+=1;print('PASS',label,flush=True)


def symbolic_checks():
    c,l,h,s,r,u,v=sp.symbols('c ell h sigma rho u v')
    phi=c*c+l*c+h;f=s+r*c
    T=sp.Matrix([[0,-h],[1,-l]])
    check(T*T+l*T+h*sp.eye(2)==sp.zeros(2),'companion quadratic recurrence')
    check(sp.expand(c*f-r*phi-(-h*r+(s-l*r)*c))==0,'bundled c-overlap')
    delta=s*v-u*r
    vi=sp.Matrix([s,r]);vj=sp.Matrix([u,v])
    check(v*vi-r*vj==sp.Matrix([delta,0]),'minor times e0 in column module')
    check(-u*vi+s*vj==sp.Matrix([0,delta]),'minor times e1 in column module')
    # Independent Cauchy-Binet identity for the two-generator annihilator square.
    a=sp.symbols('a:6');b=sp.symbols('b:6')
    V=sp.Matrix(2,3,a);C=sp.Matrix(3,2,b)
    rhs=sum(V[:,list(ix)].det()*C[list(ix),:].det() for ix in itertools.combinations(range(3),2))
    check(sp.expand((V*C).det()-rhs)==0,'annihilator-square determinant transfer')
    x=sp.symbols('x')
    for d in (4,7,12):
        ph=c*c-x**(2*d);ff=x**(d+1)*(c-x**d)
        sig=-x**(2*d+1);rho=x**(d+1)
        vec=sp.Matrix([sig,rho]);Tv=sp.Matrix([x**(2*d)*rho,sig])
        check(Tv==-x**d*vec and sp.expand(ph.subs(c,x**d))==0
              and sp.expand(ff.subs(c,x**d))==0,
              f'd={d} finite-entry-ideal hostile control survives')
    check(all(N<2*d for N,d in ((8,5),(15,8),(22,12))),
          'weight obstruction thresholds (illustrations, proof is in note)')


def axis_certificates(max_d):
    data=[]
    for d in range(4,max_d+1):
        p=30071
        while not sp.sqrt_mod(3*d,p,all_roots=True):p=int(sp.nextprime(p))
        for root in sp.sqrt_mod(3*d,p,all_roots=True):
            rr,xs,fs,b,L,_=build(d,p,int(root),active=[1]);n=d-1
            pairs=[];cp=[]
            for e,f in zip(range(2*d,4*d-3),fs):
                pure=(e,)+(0,)*(n-1);cross=(e-d,)+(0,)*(n-2)+(1,)
                pairs.append([e,int(f.get(pure,0)),int(f.get(cross,0))])
                if e%d==0:
                    m=(0,)*(n-1)+(e//d,)
                    cp.append([e,int(f.get(m,0))])
            check(all(a and b for e,a,b in pairs),f'axis support d={d} p={p} root={root}')
            check(all(a for e,a in cp),f'c-axis rows d={d} root={root}')
            data.append(dict(d=d,p=p,root=int(root),pairs=pairs,c_pure=cp))
    return data


def order_key(weights,name):
    def key(m):
        sec={'rev':tuple(-x for x in m[::-1]),'lex':m,'clex':m[::-1],
             'deg':(sum(m),)+m,'mindeg':(-sum(m),)+m}[name]
        return (sum(a*b for a,b in zip(m,weights)),)+sec
    return key


def order_probe(d,root,name):
    rr,xs,fs,b,L,_=build(d,root=root);weights=list(range(1,d-1))+[d]
    r2=rr.clone(order=order_key(weights,name))
    G=groebner([r2.from_dict(f) for f in fs],r2)
    ms=minkeys([g.LM for g in G]);st=staircase(ms,weights)
    if d==4:
        expected={'rev':([8,6,4],20),'lex':([8,7,4],23),
                  'clex':([15,6,2],12),'deg':([8,7,4],23),'mindeg':([15,6,2],12)}
        pp,num=expected[name];length,top=66,14
    else:pp,num,length,top=[22,11,6,2],54,338,21
    check(powers(ms)==pp and len(ms)==num and st[:2]==(length,top),
          f'MODULAR staircase d={d} root={root} order={name}')
    check(sum(1 for m in ms if sum(a*b for a,b in zip(m,weights))==2*d)==1
          and not (pp[0]==2*d and pp[-1]==2),
          f'unique minimal-weight initial monomial d={d} order={name}')
    if name=='clex':
        low=[tuple(m[:-1]) for m in ms if m[-1]==0]
        high=minkeys([tuple(m[:-1]) for m in ms if m[-1]<=1])
        lens=(staircase(low,weights[:-1])[0],staircase(high,weights[:-1])[0])
        check(lens==((53,13) if d==4 else (296,42)),f'two-layer lengths d={d} root={root}')
    return dict(d=d,p=30071,root=root,order=name,powers=pp,generators=ms,
                length=length,top=top,hilbert=st[2])


def module_probes():
    results=[]
    for d in (4,5,6):
        rr,xs,fs,b,L,root=build(d);phi,h,ell,cols=companion(rr,xs,fs,d)
        # Independent division in an actual c-block polynomial ring.
        block=rr.clone(order=lambda m:(m[-1],)+m[:-1])
        for i,f in enumerate(fs[1:]):
            _,rem=block.from_dict(f).div([block.from_dict(phi)])
            s,r=cols[2*i]
            check(rem==block.from_dict(s+xs[-1]*r),f'independent monic division d={d} row={i}')
        sr,*ys=ring(','.join(str(x) for x in xs[:-1]),GF(30071),order='grevlex')
        conv=lambda f:sr.from_dict({m[:-1]:a for m,a in f.items()})
        pols=list(set(conv(a).monic() for col in cols for a in col if a))
        G=groebner(pols,sr);ms=minkeys([g.LM for g in G]);st=staircase(ms,list(range(1,d-1)))
        check(powers(ms)==list(range(d+1,3,-1)) and st[0]=={4:13,5:42,6:129}[d],
              f'MODULAR entry-ideal pattern d={d}')
        results.append(dict(d=d,kind='entries',powers=powers(ms),generators=ms,length=st[0],top=st[1]))
        if d==4:
            pols=[conv(a*v-u*b) for (a,b),(u,v) in itertools.combinations(cols,2)]
            G=groebner([f for f in pols if f],sr);ms=minkeys([g.LM for g in G])
            st=staircase(ms,[1,2])
            check(powers(ms)==[15,10] and st[0]==84,'MODULAR determinant ideal d=4')
            results.append(dict(d=d,kind='minors',powers=powers(ms),generators=ms,length=st[0],top=st[1]))
    return results


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--emit',type=Path)
    parser.add_argument('--max-d',type=int,default=30)
    args=parser.parse_args()
    if not 4<=args.max_d<=30:parser.error('--max-d must be in [4,30]')
    def timeout(*_):raise TimeoutError('50-second hard checker cap')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(50);start=time.monotonic()
    symbolic_checks()
    for d in range(4,9):
        for root in sp.sqrt_mod(3*d,30071,all_roots=True):
            rr,xs,fs,b,L,_=build(d,root=int(root))
            check(original_oracle(rr,xs,fs,b,L,d),f'original-square oracle d={d} root={root}')
    rr,xs,fs,b,L,_=build(3,root=3,active=[])
    check(not b and all(not f for f in fs),'d=3 lambda=-1/4 c-axis exception retained')
    data={'axis_certificates':axis_certificates(args.max_d),'orders':[]}
    for root in (14122,15949):
        for name in ('rev','lex','clex','deg','mindeg'):
            data['orders'].append(order_probe(4,root,name))
    for root in (3131,26940):data['orders'].append(order_probe(5,root,'clex'))
    a=next(v['generators'] for v in data['orders'] if v['d']==4 and v['order']=='clex')
    b=next(v['generators'] for v in data['orders'] if v['d']==5)
    restricted=[tuple(m[:2])+tuple(m[3:]) for m in b if m[2]==0]
    check(all(any(all(x<=y for x,y in zip(g,m)) for g in a) for m in restricted),
          'MODULAR descending inclusion d=5 restriction into d=4')
    data['modules']=module_probes()
    if args.emit:
        args.emit.parent.mkdir(parents=True,exist_ok=True)
        args.emit.write_text(json.dumps(data,indent=2)+'\n')
    signal.alarm(0)
    print(f'PASS TOTAL {PASS}; {time.monotonic()-start:.3f} seconds; no Q-Groebner bases')

if __name__=='__main__':main()
