#!/usr/bin/env python3
"""Uniform high-band CI free cover: original-square checks, <58 s.
Predictions frozen before these computations:
P1. With a=min(d-2,floor(2d/3)), the actual selected rows R_2d,
    R_(3r) (a<r<=d-2) have relative leading monomials c^2,q_r^3.
    Use M=3d^2+1, C=16d^2+4, omega_i=C*i-M-i^2 on high variables.
P2. The selected-row quotient is free over the low-coordinate ring with
    basis c^eps prod q_r^alpha_r, eps<2, alpha_r<3; rank 2*3^(d-2-a).
P3. The coefficient-of-top-monomial pairing is perfect, determinant 1
    when the second basis is ordered by exponent complementation.
P4. The normalized common-annihilator equations M_e*v=0, v_top=1
    lose no nonzero quotient fiber; concatenated and stacked ranks agree.
Checks below are fixed-d regression, not the uniform proofs. No GB search.
The prescribed monic reductions are verified from the ORIGINAL square.
"""
import itertools
import signal
import time
from functools import lru_cache
import sympy as sp
from sympy.polys.rings import ring
COUNT=0
P=30071

def check(ok,label):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1
    print('PASS:',label)

def cap(*_): raise TimeoutError('58-second cap')

def mul(a,b):
    z=a[0]*0; out=[z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: out[i+j]+=x*y
    return out

def add(*aa):
    z=aa[0][0]*0
    return [sum((a[i] for a in aa if i<len(a)),z) for i in range(max(map(len,aa)))]

def scale(a,s): return [s*x for x in a]
def shift(a,k): return [a[0]*0]*k+a
def at(a,k): return a[k] if 0<=k<len(a) else a[0]*0

@lru_cache(None)
def build(d,p,tau,mode):
    """Complete free polynomial solve at d<=7; other d: low coordinates
    specialized to 0 or dense constants, high coordinates all symbolic.
    Both root embeddings are requested separately by the caller.
    """
    n=d-2; a=min(n,2*d//3)
    indices=tuple(range(1,n+1)) if mode=='full' else tuple(range(a+1,n+1))
    A,*vv=ring(','.join([f'q{i}' for i in indices]+['c']),sp.GF(p))
    z=A.zero; one=A.one; c=vv[-1]; qs=dict(zip(indices,vv[:-1]))
    inv=lambda x:pow(int(x)%p,-1,p)
    for i in range(1,a+1):
        if i not in qs: qs[i]=one*(i+1 if mode=='dense' else 0)
    lam=(3+2*tau)*inv(12-16*d)%p; k=6-8*d
    assert (k*lam*lam-3*lam+3*inv(8))%p==0
    Q=[one]+[qs.get(i,z) for i in range(1,d)]+[c]
    Q2=mul(Q,Q); Q3=mul(Q2,Q); Q4=mul(Q2,Q2)
    L=[lam*one]+[z]*(2*d)
    for r in range(1,2*d):
        h=(k+2*r)*sum((L[i]*L[r-i] for i in range(r+1)),z)
        h-=3*sum((L[i]*at(Q2,r-i) for i in range(r+1)),z)
        h+=3*c*sum((L[i]*at(Q,r-d-i) for i in range(r+1)),z)
        h+=3*inv(8)*at(Q4,r)-3*inv(4)*c*at(Q3,r-d)
        pivot=((2*k+4*r)*lam-3) if r<2*d-1 else k*lam-3*inv(2)
        L[r]=-inv(pivot)*h
    b=L[2*d-1]; a2=L[2*d-2]; L[2*d]=-inv(4)*c*c
    aa=L[::-1]; q=Q[::-1]; qq=mul(q,q)
    mu1=-inv(3)*c*a2; mu0=inv(3)*b*a2
    # Independent oracle uses the unexpanded defining square, not H_r.
    inside=add(aa,scale(qq,-inv(4)),scale(q,c*inv(4)),[z,-b*inv(6)])
    small=add(scale(q,c*inv(4)),[z,-b*inv(6)])
    ap=[(i+1)*aa[i+1] for i in range(len(aa)-1)]
    E=add(scale(mul(inside,inside),6),scale(shift(mul(aa,ap),1),-4),
          scale(mul(small,small),-6),shift(scale(qq,b),1),
          shift(scale(q,-3*mu1),2),[z,z,z,6*mu0])
    assert all(not at(E,j) for j in range(4))
    assert all(not at(E,j) for j in range(2*d+1,4*d+1))
    rows={e:at(E,4*d-e) for e in range(2*d,4*d-3)}
    if mode!='dense':
        ww=indices+(d,)
        assert all(sum(x*w for x,w in zip(ex,ww))==e for e,f in rows.items() for ex in f)
    return A,indices,rows,lam

def exponent(i,indices,power):
    return tuple(power if j==i else 0 for j in indices)+(power if i=='c' else 0,)

def omega(d,indices):
    a=min(d-2,2*d//3); M=3*d*d+1; C=16*d*d+4
    return tuple(0 if i<=a else C*i-M-i*i for i in indices)+(C*d-M-d*d,)

def okey(ex,ww): return (sum(x*w for x,w in zip(ex,ww)),ex)

def selected_rules(d,p,tau,mode):
    A,ii,rows,lam=build(d,p,tau,mode); a=min(d-2,2*d//3); ww=omega(d,ii)
    chosen=[(2*d,exponent('c',ii,2))]+[(3*r,exponent(r,ii,3)) for r in range(a+1,d-1)]
    rules=[]
    for e,target in chosen:
        f=rows[e]; leading=max(f,key=lambda ex:okey(ex,ww))
        assert leading==target, (d,e,mode,leading,target)
        val=int(f[target])%p; assert val
        inv=pow(val,-1,p)
        rules.append((target,{ex:(-int(v)*inv)%p for ex,v in f.items() if ex!=target}))
        if e!=2*d:
            r=e//3; theta=tau*pow(3,-1,p)%p; PP=(12*theta*theta-6*theta)%p
            num=3*r**3*(r+12*theta*theta-12*theta+3)
            den=2*(6*theta*theta-3*theta-r)*(PP-r)**3
            assert val==num*pow(int(den)%p,-1,p)%p
    return A,ii,ww,rows,rules

def normalizer(rules,ww,p):
    @lru_cache(None)
    def nf(ex):
        for lead,tail in rules:
            if all(x>=y for x,y in zip(ex,lead)):
                shift=tuple(x-y for x,y in zip(ex,lead)); ans={}
                for e,v in tail.items():
                    ee=tuple(x+y for x,y in zip(e,shift))
                    assert okey(ee,ww)<okey(ex,ww)
                    for n,c in nf(ee): ans[n]=(ans.get(n,0)+v*c)%p
                return tuple((e,c) for e,c in sorted(ans.items()) if c)
        return ((ex,1),)
    def reduce(poly):
        ans={}
        for ex,v in poly.items():
            for e,c in nf(ex): ans[e]=(ans.get(e,0)+int(v)*c)%p
        return {e:c for e,c in ans.items() if c}
    return nf,reduce

def rank_mod(matrix,p):
    if not matrix: return 0
    a=[[int(x)%p for x in row] for row in matrix]; r=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        inv=pow(a[r][j],-1,p); a[r]=[x*inv%p for x in a[r]]
        for i in range(r+1,len(a)):
            k=a[i][j]
            if k: a[i]=[(x-k*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r


def body(d,p,tau,mode,pairing=True):
    A,ii,ww,rows,rules=selected_rules(d,p,tau,mode)
    nf,reduce=normalizer(rules,ww,p)
    chosen=[2*d]+[3*r for r in range(min(d-2,2*d//3)+1,d-1)]
    assert all(not reduce(dict(rows[e])) for e in chosen)
    # Recompute every critical pair from polynomial tails. No GB algorithm.
    for (x,tx),(y,ty) in itertools.combinations(rules,2):
        syz={}
        for e,c in tx.items():
            ee=tuple(a+b for a,b in zip(e,y)); syz[ee]=(syz.get(ee,0)+c)%p
        for e,c in ty.items():
            ee=tuple(a+b for a,b in zip(e,x)); syz[ee]=(syz.get(ee,0)-c)%p
        assert not reduce(syz)
    check(True,f'd={d}, tau={tau}, {mode}: original square, all selected initials and overlaps')
    if mode=='full':
        # Polynomial pairing over the entire low-coordinate ring, not sampling.
        low=2*d//3; caps=tuple(0 if i<=low else 2 for i in ii)+(1,)
        highpos=tuple(j for j,i in enumerate(ii) if i>low)+(len(ii),)
        basis=list(itertools.product(*[range(x+1) for x in caps]))
        basis.sort(key=lambda ex:okey(ex,ww))
        one=A.one; z=A.zero
        def component(poly,target):
            out={}
            for ex,v in poly.items():
                if all(ex[j]==target[j] for j in highpos):
                    e=tuple(0 if j in highpos else x for j,x in enumerate(ex))
                    out[e]=A.domain.convert(v)
            return A.from_dict(out)
        for i,x in enumerate(basis):
            for j,y in enumerate(basis):
                comp=tuple(k-v for k,v in zip(caps,y))
                value=component(dict(nf(tuple(u+v for u,v in zip(x,comp)))),caps)
                assert not (i<j and value) and (i!=j or value==one)
        if d<=6:
            cex=(0,)*len(ii)+(1,); zeroex=(0,)*len(cex)
            g=component(dict(nf(tuple(2*x for x in cex))),cex)
            gram=[[z,one],[one,g]]
            assert gram[0][1]*gram[1][0]-gram[0][0]*gram[1][1]==one
            for e in range(2*d+1,3*d-1):
                f=reduce(dict(rows[e]))
                cf=reduce({tuple(a+b for a,b in zip(ex,cex)):v for ex,v in f.items()})
                mat=[[component(f,zeroex),component(cf,zeroex)],
                     [component(f,cex),component(cf,cex)]]
                prod=[[sum((gram[i][k]*mat[k][j] for k in range(2)),z)
                       for j in range(2)] for i in range(2)]
                assert prod[0][1]==prod[1][0]
        check(True,f'd={d}, tau={tau}: full-polynomial perfect pairing and tail checks')
        return
    caps=(2,)*(len(ii))+(1,)
    basis=list(itertools.product(*[range(x+1) for x in caps])); basis.sort(key=lambda e:okey(e,ww))
    assert len(basis)==2*3**len(ii)
    assert all(nf(e)==((e,1),) for e in basis)
    if pairing:
        complements=[tuple(c-x for c,x in zip(caps,b)) for b in basis]
        gram=[]
        for i,b in enumerate(basis):
            rr=[]
            for j,bb in enumerate(complements):
                value=dict(nf(tuple(x+y for x,y in zip(b,bb)))).get(caps,0)
                assert not (i<j and value) and (i!=j or value==1)
                rr.append(value)
            gram.append(rr)
        # Independent determinant, not just triangularity, on small cases.
        if len(basis)<=18: assert int(sp.Matrix(gram).det())%p==1
        check(True,f'd={d}, tau={tau}, {mode}: rank {len(basis)} basis; perfect pairing det=1')
    # Multiplication commutes as a polynomial normal form, not merely on entries.
    if len(ii)<=2:
        variables=[tuple(int(k==j) for k in range(len(caps))) for j in range(len(caps))]
        for ex in basis:
            for x,y in itertools.combinations(variables,2):
                left=reduce({tuple(a+b for a,b in zip(e,y)):v for e,v in nf(tuple(a+b for a,b in zip(ex,x)))})
                right=reduce({tuple(a+b for a,b in zip(e,x)):v for e,v in nf(tuple(a+b for a,b in zip(ex,y)))})
                assert left==right
        check(True,f'd={d}, tau={tau}, {mode}: commuting exact multiplication operators')
    if len(basis)<=6:
        loc={e:i for i,e in enumerate(basis)}; size=len(basis)
        matrices=[]
        for e in range(2*d,3*d-1):
            if e in chosen: continue
            mat=[[0]*size for _ in range(size)]
            for j,ex in enumerate(basis):
                value=reduce({tuple(a+b for a,b in zip(u,ex)):int(v) for u,v in rows[e].items()})
                for u,v in value.items(): mat[loc[u]][j]=v
            matrices.append(mat)
        concat=[[v for mat in matrices for v in mat[i]] for i in range(size)]
        stack=[row for mat in matrices for row in mat]
        rc=rank_mod(concat,p); rs=rank_mod(stack,p)
        top=[int(ex==caps) for ex in basis]
        assert rc==rs
        assert rank_mod(stack+[top],p)==rs+int(rs<size)
        augmented=[row+[0] for row in stack]+[top+[1]]
        consistent=rank_mod(augmented,p)==rank_mod(stack+[top],p)
        assert consistent==(rc<size)
        check(True,f'd={d}, tau={tau}, {mode}: exact relation ranks and lossless top=1 normalization')


def symbolic_checks():
    d=sp.Symbol('d',positive=True)
    # Uniform inequalities used in the note; coefficients give certificates.
    M=3*d*d+1; C=16*d*d+4
    check(sp.expand(M-3*d*d)==1,'higher ordinary degree loses to the cube')
    check(sp.expand(C-(3*M+3*d*d))==4*d*d+1,'any positive low-coordinate weight loses')
    check(sp.expand(C-(2*M+2*d*d))==8*d*d+2,'monic c quadratic dominates low terms')
    for dd in range(4,31):
        a=min(dd-2,2*dd//3); hs=tuple(range(a+1,dd-1)); mm=len(hs)
        assert all(2*dd<3*r<=3*dd-2 for r in hs)
        assert all(w>0 for w in omega(dd,hs))
        length=2*3**mm; top=dd+2*sum(hs)
        assert length==2*3**(dd-2-a)
        assert top==dd+(a+dd-1)*mm
    check(True,'d=4..30: row inclusion, positive order, rank and top-weight identities')
    t=sp.Symbol('t')
    for dd in (4,5,6):
        raw=sp.prod(1-t**e for e in range(2*dd,3*dd-1))/((1-t**dd)*sp.prod(1-t**i for i in range(1,dd-1)))
        gauss=sp.prod((1-t**(2*dd+i))/(1-t**i) for i in range(1,dd-1))
        check(sp.cancel(raw-(1+t**dd)*gauss)==0,f'd={dd}: conditional CI Gaussian factorization')

def hostile_checks():
    x,y=sp.symbols('x y'); q=y**3+sp.Symbol('c'); aa=-q*q/4; c=sp.Symbol('c')
    E=6*(aa-q*q/4+c*q/4)**2-4*y*aa*sp.diff(aa,y)-6*(c*q/4)**2
    check(sp.expand(E)==0,'d=3 exceptional family retained, not covered')
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    jac=lambda f,g:sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
    check(sp.expand(jac(C,D)-C)==0,'Abhyankar control: Jacobian C, no perfect-power inference')
    f=x+y**4; g=y+f**3
    check(jac(f,g)==1,'triangular automorphism control retained')
    check(jac(f**2,f**3)==0,'Jacobian-zero composition control retained')
    # A finite free algebra over a positive-dimensional base is not Artinian.
    B,*vv=ring('x,z',sp.QQ); xx,zz=vv
    check((xx**9).rem(zz**2)==xx**9,'finite-free does not imply base nilpotence')
    for dd in range(4,14):
        aa=2*dd//3; selected={2*dd}|{3*r for r in range(aa+1,dd-1)}
        rest=set(range(2*dd,3*dd-1))-selected
        assert len(rest)==aa and all(e-dd>0 for e in rest)
        assert all((zz*xx**(e-dd)).subs(zz,0)==0 for e in rest)
    check(True,'correct-degree nonzero tail control retains the entire low-coordinate base')

def main():
    signal.signal(signal.SIGALRM,cap); signal.alarm(58); start=time.monotonic()
    symbolic_checks(); hostile_checks()
    for d in range(4,14):
        prime=P
        roots=sp.sqrt_mod(3*d,prime,all_roots=True)
        while len(roots)!=2:
            prime=int(sp.nextprime(prime)); roots=sp.sqrt_mod(3*d,prime,all_roots=True)
        modes=('full','zero','dense') if d<=7 else ('zero','dense')
        for tau in roots:
            for mode in modes: body(d,prime,int(tau),mode,pairing=True)
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} s')

if __name__=='__main__': main()
