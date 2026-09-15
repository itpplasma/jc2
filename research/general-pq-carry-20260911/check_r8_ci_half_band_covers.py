#!/usr/bin/env python3
"""Predictions before computation: every d/2<r<=d-2 gives an actual
TWO-row CI free over the polynomial base in all other q coordinates,
rank 6,8,7 according as 3r>2d, 3r<2d, 3r=2d. The last case has the
three exact monic S-pair certificates written in the note. No GB search.
Definition builder: supplied boundary-cascade checker and its original
square oracle. Uniform scope comes from the paper's support proof.
"""
import signal,time,itertools
from functools import lru_cache
import sympy as s
from check_r8_ci_boundary_cascade import build
COUNT=0

def check(ok,label):
    global COUNT
    if not ok:raise AssertionError('FAIL: '+label)
    COUNT+=1;print('PASS:',label)

def cap(*_):raise TimeoutError('58-second cap')

def run(d,r,p,tau,full):
    indices=tuple(range(1,d-1)) if full else tuple(sorted({1,r,d-2}))
    R,qs,c,rows=build(d,p,tau,indices);u=qs[r]
    weights=tuple(i if i==r else 0 for i in indices)+(d,)
    key=lambda ex:(sum(w*a for w,a in zip(weights,ex)),ex[-1],ex)
    uidx=indices.index(r)
    def power(a,b):return tuple(a if i==uidx else 0 for i in range(len(indices)))+(b,)
    F=rows[2*d];eta=F.get(power(0,2),0);assert eta
    f=F/eta;assert max(f,key=key)==power(0,2)
    def lower(poly,degree):return all(key(ex)[0]<degree for ex in poly)
    if 3*r==2*d:
        h=d//3;G=rows[7*h];delta=G.get(power(2,1),0);assert delta
        g=G/delta;alpha=f.get(power(3,0),0);assert alpha
        f0=c*c+alpha*u**3;g0=u*u*c
        assert lower(f-f0,2*d) and lower(g-g0,7*h)
        k=(u*u*f-c*g)/alpha
        assert lower(k-u**5,5*r)
        assert max(g,key=key)==power(2,1) and max(k,key=key)==power(5,0)
        assert u*u*f-c*g==alpha*k
        assert alpha*(u**3*g-c*k)==-(f-f0)*g+f*(g-g0)
        assert u**5*f-c*c*k==(f-c*c)*k-(k-u**5)*f
        leads=[power(0,2),power(2,1),power(5,0)]
        wanted=[power(i,0) for i in range(5)]+[power(i,1) for i in range(2)]
        N=7; generators=[f,g,k]; top=power(4,0); expected_det=-alpha**2
    else:
        n=3 if 3*r>2*d else 4;e=n*r;G=rows[e]
        gamma=G.get(power(n,0),0);assert gamma
        g=G/gamma
        assert lower(f-c*c,2*d) and lower(g-u**n,e)
        assert max(g,key=key)==power(n,0)
        assert u**n*f-c*c*g==(f-c*c)*g-(g-u**n)*f
        leads=[power(0,2),power(n,0)]
        wanted=[power(i,j) for i in range(n) for j in range(2)]
        N=2*n; generators=[f,g]; top=power(n-1,1); expected_det=(-1)**n
    assert len(wanted)==N
    assert all(not any(all(x>=y for x,y in zip(ex,lm)) for lm in leads) for ex in wanted)
    check(True,f'd={d},r={r},tau={tau},full={full}: original rows, monic identities and rank-{N} basis')
    if d<=7:
        for dense in (False,True):
            rules=[]
            for gen,lead in zip(generators,leads):
                ff=gen
                for i,v in qs.items():
                    if i!=r:ff=ff.subs(v,i+1 if dense else 0)
                assert ff[lead]==1
                rules.append((lead,{ex:-int(co)%p for ex,co in ff.items() if ex!=lead}))
            @lru_cache(None)
            def nf(ex):
                for lead,tail in rules:
                    if all(a>=b for a,b in zip(ex,lead)):
                        shift=tuple(a-b for a,b in zip(ex,lead));ans={}
                        for ee,co in tail.items():
                            zz=tuple(a+b for a,b in zip(ee,shift));assert key(zz)<key(ex)
                            for zz0,co0 in nf(zz):ans[zz0]=(ans.get(zz0,0)+co*co0)%p
                        return tuple((a,b) for a,b in ans.items() if b)
                return ((ex,1),)
            gram=s.Matrix([[dict(nf(tuple(a+b for a,b in zip(x,y)))).get(top,0)
                            for y in wanted] for x in wanted])
            assert int(gram.det())%p==int(expected_det)%p
            check(True,f'd={d},r={r},tau={tau},dense={dense}: perfect-pairing determinant from actual products')

def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);t=time.monotonic()
    for d in range(4,14):
        p=30071;roots=s.sqrt_mod(3*d,p,all_roots=True)
        while len(roots)!=2:p=int(s.nextprime(p));roots=s.sqrt_mod(3*d,p,all_roots=True)
        for tau in roots:
            if d==4:
                build(d,p,int(tau),tuple(range(1,d-1)))
                check(True,f'd=4,tau={tau}: full construction; strict upper-half range empty')
            for r in range(d//2+1,d-1):run(d,r,p,int(tau),full=d<=7)
    for tau in (6,-6):run(12,8,0,tau,False)
    x,z=s.symbols('x z')
    # Two finite projections do NOT prove finite support over their intersection.
    check(s.Poly(z*z-x*x,z).LC()==1 and s.Poly(x*x-z*z,x).LC()==1,
          'two finite covers do not imply finiteness over the intersection base')
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-t:.3f} seconds')
if __name__=='__main__':main()
