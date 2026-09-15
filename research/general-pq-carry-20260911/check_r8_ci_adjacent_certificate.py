#!/usr/bin/env python3
"""Predictions frozen before computation.
For d=3h+2,h>=2,r=2h+1 and q_i=0 ONLY for i<r, all higher q and c
remain. Exact polynomial cofactors give u^(2h+3) in J_d. The marked
coefficient K_h is a unit by the sibling cubic-resolvent paper theorem.
The certificate uses no free-coordinate inverse; its homogeneous lift
adds a pure-power leading term over the smaller base q_1,...,q_(r-1).
No Groebner search; original square builder; 58-second hard cap.
"""
import itertools,signal,time
import sympy as sp
from check_r8_ci_boundary_cascade import build,addcert,ev
from check_r8_ci_cubic_resolvent import roots,compact_coefficients
COUNT=0

def check(ok,label):
    global COUNT
    if not ok:raise AssertionError('FAIL: '+label)
    COUNT+=1;print('PASS:',label)

def cap(*_):raise TimeoutError('58-second cap')

def certificate(h,p,tau):
    d=3*h+2;r=2*h+1;m=h-1;ii=tuple(range(r,d-1))
    R,qs,c,rows=build(d,p,tau,ii);u=qs[r];w=qs[r+1]
    one=R.one;zero=R.zero;field=R.domain
    aa={0:field.one,1:field.one};cc={1:{}}
    vi={j:qs[r+j] for j in range(1,m+1)}
    def key(a,b=0):return (a,)+(0,)*(len(ii)-1)+(b,)
    def normalized_value(poly):
        val=field.zero
        for ex,co in poly.items():
            assert ex[-1]==0
            for j,nn in enumerate(ex[:-1]):
                if nn:co*=aa[j]**nn
            val+=co
        return val
    def telescoping(ex):
        """Cofactors for u*(product B_i - product b_i), B_i=u^(i-1)v_i,
        b_i=A_i*w^i. Repetitions matter. All factors have positive index.
        """
        ids=[j for j in range(1,m+1) for _ in range(ex[j])]
        BB=[u**(j-1)*vi[j] for j in ids]
        bb=[aa[j]*w**j for j in ids]
        out={}
        for t,j in enumerate(ids):
            mult=sp.prod(BB[:t])*sp.prod(bb[t+1:])
            out=addcert(out,cc[j],mult)
        return out,sp.prod(aa[j] for j in ids),sum(ids)
    for j in range(2,h):
        e=3*r+j;G=rows[e];target=u*u*vi[j]
        beta=G.get(next(iter(target)),0);assert beta
        tail=G-beta*target
        aa[j]=-normalized_value(tail)/beta
        out={e:u**(j-2)}
        for ex,co in tail.items():
            assert ex[-1]==0 and sum(ex[:-1])==3 and sum(i*n for i,n in enumerate(ex[:-1]))==j
            tc,_,_=telescoping(ex);out=addcert(out,tc,-co)
        cc[j]={e:f/beta for e,f in out.items()}
        assert ev(cc[j],rows)==u*(u**(j-1)*vi[j]-aa[j]*w**j)
    # The absent q_(d-1) gives an actual row, not a newly added variable.
    e=3*r+h;G=rows[e];K=normalized_value(G);assert K
    out={e:u**(h-2)}
    for ex,co in G.items():
        assert ex[-1]==0 and sum(ex[:-1])==3
        tc,_,j=telescoping(ex);assert j==h
        out=addcert(out,tc,-co)
    cw={e:f/K for e,f in out.items()}
    assert ev(cw,rows)==u*w**h
    # Original quartic includes the b-resonance; all c terms are retained.
    F=rows[4*r];gamma=F.get(key(4),0);assert gamma
    tail=F-gamma*u**4;L=r-2;out={4*r:u**L}
    for ex,co in tail.items():
        qdegree=sum(ex[:-1]);j=sum(i*n for i,n in enumerate(ex[:-1]));cexp=ex[-1]
        assert (qdegree,cexp,j) in ((3,0,r),(2,1,h)),(h,ex)
        power=L+qdegree-j;assert power>=1
        tc,prodA,excess=telescoping(ex);assert excess==j and j>=h
        mult=co*c**cexp*u**(power-1)
        out=addcert(out,tc,-mult)
        out=addcert(out,cw,-mult*prodA*w**(j-h))
    out={e:f/gamma for e,f in out.items()};N=r+2
    assert ev(out,rows)==u**N
    assert all(2*d<=e<=3*d-2 for e in out)
    ww=ii+(d,)
    assert all(sum(a*b for a,b in zip(ex,ww))+e==N*r for e,f in out.items() for ex in f)
    check(True,f'd={d}, tau={tau}: exact u^{N} certificate, ALL higher q and c retained')
    return R,ii,out

def lifted(h,p,tau,full=False):
    src,ii,cert=certificate(h,p,tau)
    d=3*h+2;r=2*h+1;N=r+2
    jj=tuple(range(1,d-1)) if full else (1,)+ii
    R,qs,c,rows=build(d,p,tau,jj)
    pos=[jj.index(i) for i in ii]+[len(jj)]
    def lift_poly(f):
        out={}
        for ex,co in f.items():
            ee=[0]*(len(jj)+1)
            for k,i in enumerate(pos):ee[i]=ex[k]
            out[tuple(ee)]=co
        return R.from_dict(out)
    F=sum((lift_poly(f)*rows[e] for e,f in cert.items()),R.zero);u=qs[r]
    assert all(any(ex[k] for k,i in enumerate(jj) if i<r) for ex in F-u**N)
    M=3*d*d+1;C=(N+4)*(M+d*d)+1
    weights=tuple(0 if i<r else C*i-M-i*i for i in jj)+(C*d-M-d*d,)
    order=lambda ex:(sum(a*b for a,b in zip(ex,weights)),ex)
    assert max(F,key=order)==next(iter(u**N)) and F[next(iter(u**N))]==1
    targets=[c*c]+[qs[j]**3 for j in range(r+1,d-1)]
    chosen=[2*d]+[3*j for j in range(r+1,d-1)]
    for e,mon in zip(chosen,targets):assert max(rows[e],key=order)==next(iter(mon))
    leads=[next(iter(u**N))]+[next(iter(mon)) for mon in targets]
    assert all(all(not (a and b) for a,b in zip(x,y)) for x,y in itertools.combinations(leads,2))
    check(True,f'd={d}, tau={tau}: actual homogeneous lift and coprime leading powers; full={full}')


def controls():
    x,w=sp.symbols('x w')
    for j in range(2,30):
        # Algebraic telescoping identity independent of any GGV coefficients.
        aa=sp.symbols('a:3');bb=sp.symbols('b:3')
        rhs=sum((aa[i]-bb[i])*sp.prod(aa[:i])*sp.prod(bb[i+1:]) for i in range(3))
        assert sp.expand(rhs-sp.prod(aa)+sp.prod(bb))==0
    check(True,'independent product-difference identity used by every cofactor')
    # u*w^h=0 does not alone force u=0: the quartic row is essential.
    check((x*w**3).subs(w,0)==0 and (x**4).subs(w,0)==x**4,
          'missing-mark relation alone does not close the u-axis')
    for h in range(2,200):
        d=3*h+2;r=2*h+1;N=r+2;M=3*d*d+1;C=(N+4)*(M+d*d)+1
        assert 3*r+h<d+2*r and 4*r<=3*d-2
        assert M>2*d*d-3*r*r and C>N*(M+r*r)
        assert 2*r+h<4*d-6*h  # |theta|<=h bounds each needed denominator.
    check(True,'uniform row windows and lift inequalities, arithmetic regression')


def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);start=time.monotonic()
    controls()
    for d in (4,5,6):
        p,rr=roots(d)
        for tau in rr:build(d,p,tau,tuple(range(1,d-1)))
        check(True,f'd={d}: full-parameter original-square calibration')
    for h in range(2,11):
        d=3*h+2;p,rr=roots(d)
        for tau in rr:
            if h<=4:lifted(h,p,tau,full=(h==2))
            else:certificate(h,p,tau)
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} seconds')
if __name__=='__main__':main()
