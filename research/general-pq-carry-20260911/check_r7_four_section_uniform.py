#!/usr/bin/env python3
"""All-d four-variable high section: exact Q(w) certificates, |w|>=6.
Predictions: h=(1,4,9,7), socle=7, Betti=(1,10,22,20,7).
The initially guessed Koszul rank 32 was FALSE: rank31, explicit cycle.
No Groebner basis or modular rank inference. Under a 55-second alarm.
"""
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from itertools import product,combinations
from functools import lru_cache
import time,signal

@lru_cache(None)
def ordmons(n,k):
    if not n:return ((),) if not k else ()
    return tuple((a,)+m for a in range(k+1) for m in ordmons(n-1,k-a))

@lru_cache(None)
def symbolic(h=4):
    w=s.Symbol('w');D=QQ.frac_field(w);ww=D.gens[0];d=ww**2/3;lam=D(3)/(4*(3-2*ww));k=6-8*d
    defects=tuple(range(h,1,-1))+(0,)
    R,T,*X=ring(','.join(['T']+['x'+str(i) for i in defects]),D)
    C=X[-1];Q=T+sum(X,R.zero)
    def der(f):return f.diff(T)*T*d+sum((f.diff(x)*x*a for x,a in zip(X,defects)),R.zero)
    def eq(A,correction=False):
        E=6*(A-Q**2/4+C*Q/4)**2-4*A*der(A)-6*(C*Q/4)**2
        if correction:
            mon=(0,)+(0,)*(len(X)-2)+(1,1)
            E+=A.get(mon,D.zero)*X[-2]*C*C*Q
        return E
    def mono(Tp,ex):return (Tp,)+tuple(ex)
    A=lam*T*T
    E=eq(A)
    for i,a in enumerate(defects):
        ex=[0]*len(X);ex[i]=1
        delta=(2*k+4*(d-a))*lam-3
        A-=E.get(mono(3,ex),D.zero)/delta*T*X[i]
    E=eq(A)
    for i in range(len(X)):
        for j in range(i,len(X)):
            if i==j==len(X)-1:continue
            ex=[0]*len(X);ex[i]+=1;ex[j]+=1
            r=2*d-defects[i]-defects[j];delta=(2*k+4*r)*lam-3
            A-=E.get(mono(2,ex),D.zero)/delta*X[i]*X[j]
    A-=C*C/4
    E=eq(A,True)
    assert all(not v for m,v in E.items() if m[0]>=3)
    eta=E.get((2,)+(0,)*(len(X)-1)+(2,),D.zero)
    assert sum(1 for m,v in E.items() if m[0]==2)==1
    cubic={}
    quartic={}
    for m,v in E.items():
        if m[-1]>=2:continue
        if m[0]==1:
            degree=sum(a*b for a,b in zip(defects,m[1:]));cubic.setdefault(degree,{})[m[1:]]=v
        elif m[0]==0:
            degree=sum(a*b for a,b in zip(defects,m[1:]));quartic.setdefault(degree,{})[m[1:]]=v
    return w,D,defects,A,E,eta,cubic,quartic

def uniform_sign(expr,w,shift=6):
    num,den=s.fraction(s.factor(expr)); assert num and den
    failed=[];count=0
    z=s.Symbol('z')
    for p in (num,den):
        _,fac=s.factor_list(p,w)
        for f,k in fac:
            if not f.has(w):continue
            for sg in (1,-1):
                cs=s.Poly(f.subs(w,sg*(z+shift)),z).all_coeffs();nz=[s.sign(c) for c in cs if c]
                if not (cs[-1]!=0 and len(set(nz))==1):failed.append((str(f),sg))
                count+=1
    return failed,count

def determinants(h=4):
    w,D,defects,A,E,eta,cs,qs=symbolic(h)
    print('BUILT',h,'cubics',list(cs),'quartics',list(qs),flush=True)
    bases={}
    for mon in ordmons(h,4):
        if mon[-1]>=2:continue
        wt=sum(a*b for a,b in zip(defects,mon));bases.setdefault(wt,[]).append(mon)
    rows={wt:[] for wt in bases}
    for wt,f in cs.items():
        for j in range(h):
            wgt=wt+defects[j]
            if wgt not in bases:continue
            new={}
            for m,c in f.items():
                mm=list(m);mm[j]+=1;mm=tuple(mm)
                if mm[-1]<2:new[mm]=c
            if new:rows[wgt].append(((wt,j),[new.get(m,D.zero) for m in bases[wgt]]))
    for wt in sorted(bases):
        n=len(bases[wt]);rs=rows[wt];selected=[];piv={}
        for lab,row in rs:
            vv=[D.to_sympy(c).subs(w,7) for c in row]
            for p,r in piv.items():
                if vv[p]:
                    f=vv[p];vv=[a-f*b for a,b in zip(vv,r)]
            nz=[i for i,v in enumerate(vv) if v]
            if nz:
                p=nz[0];v=vv[p];piv[p]=[a/v for a in vv];selected.append((lab,row))
            if len(selected)==n:break
        if len(selected)<n:
            raise AssertionError(('quartic missing',wt,n,len(selected)))
        M=s.polys.matrices.DomainMatrix.from_list([[v for v in row] for lab,row in selected],D)
        det=M.det();expr=D.to_sympy(det)
        failures,count=uniform_sign(expr,w); assert not failures
        print('DET',wt,n,[lab for lab,row in selected],'signchecks',count,'FAILED',failures,'FACT',s.factor(expr) if failures else '',flush=True)
    assert not uniform_sign(D.to_sympy(eta),w)[0]
    print('PASS eta unit',s.factor(D.to_sympy(eta)),flush=True)
    for wt,f in cs.items():
        
        for m,c in f.items():
            expr=D.to_sympy(c);failed,count=uniform_sign(expr,w);assert not failed
        print('PASS cubic units',wt,len(f),flush=True)


def select_minor(rows,D,w):
    # Matrix rows vs columns; keep independent rows at w=7 then pivot columns.
    A=s.Matrix([[D.to_sympy(c).subs(w,7) for c in row] for row in rows])
    _,ii=A.T.rref();ii=list(ii)
    if not ii:return D.one,[],[]
    _,jj=A[ii,:].rref();jj=list(jj)
    B=s.polys.matrices.DomainMatrix.from_list([[rows[i][j] for j in jj] for i in ii],D)
    return B.det(),ii,jj

def check_betti():
    w,D,W,A,E,eta,F,Q=symbolic(4);n=4
    @lru_cache(None)
    def basis(k):
        if k<0 or k>=4:return ()
        ms=[m for m in ordmons(4,k) if m[-1]<2]
        if k==3:
            piv={max(f) for f in F.values()};ms=[m for m in ms if m not in piv]
        return tuple(ms)
    B=[basis(k) for k in range(4)];assert [len(v) for v in B]==[1,4,9,7];idx=[{m:j for j,m in enumerate(bb)} for bb in B]
    def multiply(k,m,j):
        mm=list(m);mm[j]+=1;mm=tuple(mm)
        if k>=3 or mm[-1]>=2:return {}
        if k+1==3:
            f=F[sum(a*b for a,b in zip(W,mm))]
            pivot=max(f)
            if mm==pivot:return {q:-v/f[pivot] for q,v in f.items() if q!=pivot}
        return {mm:D.one}
    # Socle in ordinary degree two, decomposed by source defect.
    for e in range(9):
        src=[m for m in B[2] if sum(a*b for a,b in zip(W,m))==e]
        if not src:continue
        targets=[(j,q) for j in range(4) for q in B[3] if sum(a*b for a,b in zip(W,q))==e+W[j]]
        mat=[[multiply(2,m,j).get(q,D.zero) for m in src] for j,q in targets]
        det,ii,jj=select_minor(mat,D,w)
        assert len(ii)==len(src)
        fails,count=uniform_sign(D.to_sympy(det),w)
        print('SOCLE2',e,len(src),ii,jj,'sign',count,'FAIL',fails,flush=True);assert not fails
    # Tor_(3,5): d3: A2 exterior3 -> A3 exterior2, kernel=image(A1 exterior4).
    total_rank=0
    for e in range(20):
        cols=[(I,m) for I in combinations(range(4),3) for m in B[2] if sum(W[i] for i in I)+sum(a*b for a,b in zip(W,m))==e]
        rows=[(I,m) for I in combinations(range(4),2) for m in B[3] if sum(W[i] for i in I)+sum(a*b for a,b in zip(W,m))==e]
        if not cols:continue
        ri={v:j for j,v in enumerate(rows)};M=[[D.zero for _ in cols] for _ in rows]
        for col,(I,m) in enumerate(cols):
            for k,j in enumerate(I):
                J=I[:k]+I[k+1:]
                for q,c in multiply(2,m,j).items():M[ri[(J,q)]][col]+=(-1)**k*c
        image_d4=sum(1 for m in B[1] if sum(W)+sum(a*b for a,b in zip(W,m))==e)
        want=len(cols)-image_d4
        if not want:
            assert all(not v for row in M for v in row);continue
        det,ii,jj=select_minor(M,D,w)
        exact=s.polys.matrices.DomainMatrix.from_list(M,D).rank() if M else 0
        assert len(ii)==exact and want-exact==int(e==7)
        print('TOR3,5',e,'dimension',want-exact,flush=True)
        fails,count=uniform_sign(D.to_sympy(det),w)
        print('KOSZUL',e,len(rows),len(cols),'rank',len(ii),'minor',ii,jj,'sign',count,'FAIL',fails,flush=True);assert not fails
        total_rank+=len(ii)
    print('TOTAL KOSZUL RANK',total_rank,'expected31',flush=True)
    assert total_rank==31
    return B,multiply,(w,D,W)


def check_maps(B,multiply,params):
    w,D,W=params
    expected=[(11,3,0),(10,5,1),(12,4,1),(8,0,0)]
    for j in range(4):
        totals=[]
        for power in range(1,4):
            total=0
            for k in range(4-power):
                cols=[]
                for m in B[k]:
                    v={m:D.one}
                    for a in range(power):
                        out={}
                        for mon,c in v.items():
                            for q,cc in multiply(k+a,mon,j).items():out[q]=out.get(q,D.zero)+c*cc
                        v={q:c for q,c in out.items() if c}
                    cols.append(v)
                for defect in sorted(set(sum(a*b for a,b in zip(W,m)) for m in B[k])):
                    ids=[i for i,m in enumerate(B[k]) if sum(a*b for a,b in zip(W,m))==defect]
                    target=[m for m in B[k+power] if sum(a*b for a,b in zip(W,m))==defect+power*W[j]]
                    M=[[cols[i].get(m,D.zero) for i in ids] for m in target]
                    if not M:continue
                    det,ii,jj=select_minor(M,D,w)
                    assert s.polys.matrices.DomainMatrix.from_list(M,D).rank()==len(ii)
                    failed,count=uniform_sign(D.to_sympy(det),w);assert not failed
                    total+=len(ii)
            totals.append(total)
        assert tuple(totals)==expected[j],(j,totals)
        print('PASS all-power ranks',j,totals,'ann',21-totals[0],flush=True)

def integer_oracle():
    from check_r7_resj_hilbert_betti import build
    w,D,W,A,E,eta,F,Q=symbolic(4)
    for d in (13,16,20):
        for root in (0,1):
            R,X,weights,rows,b,L=build(d,p=0,root=root,support=range(d-4,d-1))
            def specialize(f,degree):
                out=[R.zero for _ in range(degree*d+1)]
                for mon,cf in f.items():
                    expr=D.to_sympy(cf).subs(w,(-1)**root*s.sqrt(3*d))
                    co=R.domain.from_sympy(expr)
                    r=degree*d-mon[0]*d-sum(a*z for a,z in zip(W,mon[1:]))
                    assert 0<=r<=degree*d
                    out[r]+=R.from_dict({mon[1:]:co})
                return out
            assert not b and specialize(A,2)==L
            lifted=specialize(E,4)
            assert lifted[2*d:4*d-3]==rows
            assert all(not lifted[r] for r in list(range(2*d))+list(range(4*d-3,4*d+1)))
            print('PASS independent descending-miner / symbolic-square oracle',d,root,flush=True)

def main():
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55-second cap')));signal.alarm(55)
    start=time.time();determinants();B,mul,params=check_betti();check_maps(B,mul,params);integer_oracle()
    print('PASS all-d four-section theorem, complete Betti and multiplication certificates; seconds',time.time()-start)

if __name__=='__main__':main()
