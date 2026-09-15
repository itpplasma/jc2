#!/usr/bin/env python3
"""Exact residual-ideal graded linear algebra, no Groebner-basis algorithm.
Predictions frozen in r7-resj-hilbert-betti-gpt-6-astra-pro-20260915.md.
Default: d=4 over Q(sqrt(12)), both embeddings by conjugation.
--prime is modular reconnaissance only. All runs have a 58-second cap.
The independently expanded original square checks the defining equations;
the Koszul complex and separate socle maps check each other.
"""
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ, GF
from functools import lru_cache
import time, json, itertools

@lru_cache(None)
def monomials(weights,T):
    if T<0:return ()
    if not weights:return ((),) if T==0 else ()
    return tuple((a,)+tail for a in range(T//weights[0]+1) for tail in monomials(weights[1:],T-a*weights[0]))

def build(d,p=30071,root=0,support=None):
    support=tuple(range(1,d-1)) if support is None else tuple(support)
    weights=support+(d,)
    if p:
        D=GF(p); w=D(s.sqrt_mod(3*d,p,all_roots=True)[root]); lam=(D(3)+2*w)/D(12-16*d)
    else:
        D=QQ.algebraic_field(s.sqrt(3*d)); w=D.from_sympy((-1)**root*s.sqrt(3*d)); lam=(D(3)+2*w)/D(12-16*d)
    R,*X=ring(','.join(['q'+str(i) for i in support]+['c']),D)
    c=X[-1]; z=R.zero
    Q=[R.one]+[z]*d
    for i,x in zip(weights,X):Q[i]=x
    def conv(a,b):
        out=[z for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            if not x:continue
            for j,y in enumerate(b):
                if y:out[i+j]+=x*y
        return out
    Q2=conv(Q,Q);Q3=conv(Q2,Q);Q4=conv(Q2,Q2)
    def coef(a,j):return a[j] if 0<=j<len(a) else z
    def prodcoef(a,b,j):return sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1), min(j+1,len(a)))),z)
    L=[R(lam)];k=6-8*d
    for r in range(1,2*d):
        H=(k+2*r)*prodcoef(L,L,r)-3*prodcoef(L,Q2,r)+3*c*prodcoef(L,Q,r-d)+Q4[r]*D(3)/8-3*c*coef(Q3,r-d)/4
        pivot=D(2*k+4*r)*lam-3 if r<2*d-1 else D(k)*lam-D(3)/2
        L.append(-H/pivot)
    b=L[-1];L.append(-c*c/4)
    mu1=-c*L[-3]/3;mu0=b*L[-3]/3
    LL=conv(L,L);LQ2=conv(L,Q2);LQ=conv(L,Q)
    E=[]
    for r in range(4*d+1):
        e=(k+2*r)*coef(LL,r)-3*coef(LQ2,r)+3*c*coef(LQ,r-d)-2*b*coef(L,r-(2*d-1))+D(3)*coef(Q4,r)/8-3*c*coef(Q3,r-d)/4+D(3)*b*coef(Q2,r-(2*d-1))/2-3*mu1*coef(Q,r-(3*d-2))+6*mu0*(r==4*d-3)
        E.append(e)
    assert all(not E[r] for r in list(range(2*d))+list(range(4*d-3,4*d+1)))
    return R,X,weights,E[2*d:4*d-3],b,L

def echelon(rows,D):
    piv={}
    for r in rows:
        r={i:x for i,x in r.items() if x}
        while r:
            i=min(r)
            if i in piv:
                a=r[i]; rr=piv[i]
                for j,b in rr.items():
                    t=r.get(j,D.zero)-a*b
                    if t:r[j]=t
                    elif j in r:del r[j]
            else:
                a=r[i];piv[i]={j:b/a for j,b in r.items()};break
    for i in sorted(piv,reverse=True):
        r=piv[i]
        for j in list(sorted(r)):
            if j>i and j in piv:
                a=r[j]
                for k,b in piv[j].items():
                    t=r.get(k,D.zero)-a*b
                    if t:r[k]=t
                    elif k in r:del r[k]
    return piv

class Quot:
    def __init__(self,d,p=30071,root=0,order='revlex',bound=None,support=None):
        self.d=d;self.p=p; self.R,self.X,self.W,self.F,self.b,self.L=build(d,p,root,support)
        self.D=self.R.domain;self.n=len(self.W);self.order=order;self.spaces={}
        self.bound=bound
        self.zero_bound=None
        self._mulcache={}
    def space(self,t):
        if t in self.spaces:return self.spaces[t]
        if self.zero_bound is not None and t>self.zero_bound:return ([],{},{},[],{},0)
        mons=monomials(self.W,t)
        mons=sorted(mons,key=(lambda a:tuple(-v for v in a[::-1])) if self.order=='revlex' else (lambda a:a),reverse=True)
        idx={m:i for i,m in enumerate(mons)}
        rows=[]
        for e,f in zip(range(2*self.d,4*self.d-3),self.F):
            for a in monomials(self.W,t-e):
                rows.append({idx[tuple(x+y for x,y in zip(a,m))]:c for m,c in f.items()})
        ep=echelon(rows,self.D)
        b=[i for i in range(len(mons)) if i not in ep]
        out=(mons,idx,ep,b,{m:i for i,m in enumerate(b)},len(rows))
        self.spaces[t]=out
        return out
    def reduce(self,t,f):
        if self.zero_bound is not None and t>self.zero_bound:return {}
        mons,idx,ep,b,bi,_=self.space(t);v={idx[m]:c for m,c in f.items() if c}
        for i in sorted(ep):
            if i in v:
                a=v[i]
                for j,x in ep[i].items():
                    y=v.get(j,self.D.zero)-a*x
                    if y:v[j]=y
                    elif j in v:del v[j]
        return {bi[j]:x for j,x in v.items()}
    def mul(self,t,g,deg):
        key=(t,deg,id(g))
        if key in self._mulcache:return self._mulcache[key]
        mons,idx,ep,b,bi,_=self.space(t)
        if self.zero_bound is not None and t+deg>self.zero_bound:
            return [{} for _ in b]
        tm,ti,tp,tb,tbi,_=self.space(t+deg)
        out=[]
        for j in b:
            v={}
            for exponent,co in g.items():
                mon=tuple(a+b for a,b in zip(mons[j],exponent));k=ti[mon]
                if k in tp:
                    for kk,x in tp[k].items():
                        if kk==k:continue
                        jj=tbi[kk];vv=v.get(jj,self.D.zero)-co*x
                        if vv:v[jj]=vv
                        elif jj in v:del v[jj]
                else:
                    jj=tbi[k];vv=v.get(jj,self.D.zero)+co
                    if vv:v[jj]=vv
                    elif jj in v:del v[jj]
            out.append(v)
        self._mulcache[key]=out
        return out
    def kernel(self,cols,nrow):
        rows=[{} for _ in range(nrow)]
        for j,col in enumerate(cols):
            for i,x in col.items():rows[i][j]=x
        return len(cols)-len(echelon(rows,self.D))
    def run(self,socle_bound):
        H=[]
        for t in range(socle_bound+max(self.W)+1):
            sp=self.space(t);H.append(len(sp[3]))
        assert not any(H[socle_bound+1:])
        H=H[:socle_bound+1]
        self.zero_bound=socle_bound
        soc={};ann={str(x):{} for x in self.X+[self.b]}
        mult_ranks={str(x):{} for x in self.X+[self.b]}
        for t,h in enumerate(H):
            if not h:continue
            soccols=[{} for _ in range(h)];off=0
            for g,w in zip(self.X+[self.b],list(self.W)+[2*self.d-1]):
                cols=self.mul(t,g,w);nh=len(self.space(t+w)[3]);ker=self.kernel(cols,nh)
                ann[str(g)][t]=ker;mult_ranks[str(g)][t]=h-ker
                if g in self.X:
                    for j,col in enumerate(cols):
                        for i,x in col.items():soccols[j][off+i]=x
                    off+=nh
            dim=self.kernel(soccols,off)
            if dim:soc[t]=dim
        betti={};kmax=socle_bound+sum(self.W)
        for t in range(kmax+1):
            blocks=[];dims=[]
            for i in range(self.n+1):
                block={};off=0
                for J in itertools.combinations(range(self.n),i):
                    wt=sum(self.W[j] for j in J);nh=len(self.space(t-wt)[3]) if t>=wt else 0
                    if nh:block[J]=(off,t-wt,nh);off+=nh
                blocks.append(block);dims.append(off)
            ranks=[0]
            for i in range(1,self.n+1):
                rows=[{} for _ in range(dims[i-1])]
                for J,(off,u,nh) in blocks[i].items():
                    for a,k in enumerate(J):
                        K=J[:a]+J[a+1:]
                        if K not in blocks[i-1]:continue
                        oo=blocks[i-1][K][0]
                        for j,col in enumerate(self.mul(u,self.X[k],self.W[k])):
                            for ii,co in col.items():rows[oo+ii][off+j]=co*((-1)**a)
                ranks.append(len(echelon(rows,self.D)))
            ranks.append(0)
            for i in range(self.n+1):
                hh=dims[i]-ranks[i]-ranks[i+1]
                if hh:betti.setdefault(i,{})[t]=hh
        LM=[]
        for t in range(socle_bound+max(self.W)+1):
            mons,idx,ep,*_=self.space(t)
            for i in ep:
                m=mons[i]
                if not any(all(x<=y for x,y in zip(a,m)) for a in LM):LM.append(m)
        return {'d':self.d,'p':self.p,'order':self.order,'H':H,'colength':sum(H),'socle':soc,'type':sum(soc.values()),'betti':betti,'annihilator_hilbert':ann,'multiplication_ranks':mult_ranks,'initial_ideal':[list(m) for m in LM]}

def oracle(q):
    R=q.R;D=R.to_domain();YR,y=ring('y',D);d=q.d;c=q.X[-1]
    Q=[R.one]+[R.zero]*d
    for i,x in zip(q.W,q.X):Q[i]=x
    f=YR.from_dict({(d-i,):a for i,a in enumerate(Q) if a})
    A=YR.from_dict({(2*d-i,):a for i,a in enumerate(q.L) if a})
    b=q.b;mu1=-c*q.L[-3]/3;mu0=b*q.L[-3]/3
    U=c*f/4-b*y/6;T=A-f*f/4+U
    E=6*T*T-4*y*A*A.diff(y)-6*U*U+b*y*f*f-3*mu1*y*y*f+6*mu0*y**3
    expected={4*d-e:r for e,r in zip(range(2*d,4*d-3),q.F) if r}
    assert {m[0]:a for m,a in E.items()}==expected
    print('PASS independent original-square oracle',d,q.p)

D4H=[1,1,2,2,4,4,6,6,8,7,8,6,6,3,2]
D4B={0:{0:1},1:{8:1,9:1,10:1,11:1,12:1},2:{15:2,16:2,17:3,18:1},3:{19:1,20:1,21:2}}

def main():
    import argparse,signal
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--d',type=int,default=4)
    parser.add_argument('--prime',type=int,default=0,help='0 = exact Q(sqrt(3d)); otherwise reconnaissance')
    parser.add_argument('--order',choices=['revlex','lex'],default='revlex')
    parser.add_argument('--output')
    args=parser.parse_args()
    def stop(*_):raise TimeoutError('58-second algebra cap')
    signal.signal(signal.SIGALRM,stop);signal.alarm(58)
    started=time.time()
    cap={4:14,5:21,6:30,7:39,8:49,9:61,10:74}[args.d]
    q=Quot(args.d,args.prime,order=args.order);oracle(q);ans=q.run(cap)
    for key in ['annihilator_hilbert','multiplication_ranks']:
        last=list(ans[key])[-1];ans[key]['b']=ans[key].pop(last)
    if args.d==4:
        assert ans['H']==D4H and ans['socle']=={12:1,13:1,14:2} and ans['betti']==D4B
        assert len(ans['initial_ideal'])==({'revlex':20,'lex':23}[args.order])
        assert [sum(ans['multiplication_ranks'][x].values()) for x in ['q1','q2','c','b']]==[57,51,37,19]
        print('PASS d=4 Hilbert, full socle, minimal Koszul Betti, initials, multiplication ranks')
    hs=ans['H']+[0]*sum(q.W)
    for w in q.W:
        for t in range(len(hs)-1,w-1,-1):hs[t]-=hs[t-w]
    alt=[0]*len(hs)
    for i,bb in ans['betti'].items():
        for t,n in bb.items():alt[t]+=(-1)**i*n
    assert hs==alt
    assert ans['betti'][q.n]=={t+sum(q.W):v for t,v in ans['socle'].items()}
    print('PASS Euler numerator and top Koszul homology duality')
    ans['seconds']=time.time()-started
    text=json.dumps(ans,indent=2)
    if args.output:open(args.output,'w').write(text+'\n')
    else:print(text)
    print('PASS; arithmetic', 'CHARACTERISTIC ZERO' if args.prime==0 else 'MODULAR ONLY',ans['seconds'])

if __name__=='__main__':main()
