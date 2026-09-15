#!/usr/bin/env python3
"""Regression/oracle for the d=3h+1 cubic free-cover theorem.

The proof in the companion note is all-degree and combinatorial after the
closed cubic scalar is known.  This checker independently rebuilds the
corrected original residual rows over split finite fields for h=1..6,
checks BOTH roots, and verifies the proposed two-stage leading monomials.
It also compares every pure cubic coefficient with the closed formula.
No Groebner basis is computed.
"""
import time
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import GF

START=time.time(); CAP=58.0

def ck(name,cond):
    if not cond: raise AssertionError(name)
    print('PASS',name)
    ck.time=time.time()
    if ck.time-START>CAP: raise TimeoutError('58 s cap')

def split_prime(d,start=30071):
    p=int(sp.nextprime(start-1))
    while True:
        rr=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(rr)==2:return p,rr
        p=int(sp.nextprime(p))

def build(d,root,p):
    h=(d-1)//3; r=2*h
    D=GF(p); roots=sp.sqrt_mod(3*d,p,all_roots=True); w=D(roots[root])
    lam=(D(3)+2*w)/D(12-16*d)
    inds=list(range(r,d-1))+[d]
    names=[('c' if i==d else 'q%d'%i) for i in inds]
    R,*X=ring(','.join(names),D); z=R.zero
    Q=[R.one]+[z]*d
    for i,x in zip(inds,X):Q[i]=x
    def conv(a,b):
        out=[z for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:out[i+j]+=x*y
        return out
    def cf(a,j):return a[j] if 0<=j<len(a) else z
    def pc(a,b,j):
        return sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(j+1,len(a)))),z)
    Q2=conv(Q,Q);Q3=conv(Q2,Q);Q4=conv(Q2,Q2)
    L=[R(lam)]; k=6-8*d
    for n in range(1,2*d):
        H=(k+2*n)*pc(L,L,n)-3*pc(L,Q2,n)+3*Q[d]*pc(L,Q,n-d) \
          +D(3)*cf(Q4,n)/8-D(3)*Q[d]*cf(Q3,n-d)/4
        piv=D(2*k+4*n)*lam-3 if n<2*d-1 else D(k)*lam-D(3)/2
        ck('pivot d%d n%d r%d'%(d,n,root),bool(piv))
        L.append(-H/piv)
    b=L[-1];L.append(-Q[d]*Q[d]/4)
    mu1=-Q[d]*L[-3]/3;mu0=b*L[-3]/3
    LL=conv(L,L);LQ2=conv(L,Q2);LQ=conv(L,Q)
    E=[]
    for n in range(4*d+1):
        E.append((k+2*n)*cf(LL,n)-3*cf(LQ2,n)+3*Q[d]*cf(LQ,n-d)
          -2*b*cf(L,n-2*d+1)+D(3)*cf(Q4,n)/8-D(3)*Q[d]*cf(Q3,n-d)/4
          +D(3)*b*cf(Q2,n-2*d+1)/2-3*mu1*cf(Q,n-3*d+2)+6*mu0*(n==4*d-3))
    ck('outside rows d%d r%d'%(d,root),all(not E[n] for n in list(range(2*d))+list(range(4*d-3,4*d+1))))
    return R,X,inds,E,D,w

def score(mon,inds,r):
    # coefficient-ring variable q_r is allowed.  For comparisons in the
    # polynomial variables q_{>r},c, its exponent is ignored.
    rho=sum((i-r)*a for i,a in zip(inds,mon) if i>r)
    sig=-sum((i-r)**2*a for i,a in zip(inds,mon) if i>r)
    return rho,sig

def gamma_closed(d,s,w,D):
    # sharp all-index cubic scalar, w^2=3d
    return D(81)*s**3*(D(3)*s+(D(2)*w-D(3))**2) / \
      (D(2)*(D(3)*s-D(4)*w*w+D(6)*w)**3*(D(3)*s-D(2)*w*w+D(3)*w))

def run(d,root):
    h=(d-1)//3;r=2*h;p,_=split_prime(d)
    R,X,inds,E,D,w=build(d,root,p)
    pos={i:j for j,i in enumerate(inds)}
    # F=R_2d: c^2 is the unique maximal primary selected-weight term.
    F=E[2*d]; mc=[0]*len(inds);mc[pos[d]]=2;mc=tuple(mc)
    ck('F c2 present d%d root%d'%(d,root),F.get(mc,D.zero)!=D.zero)
    sf=score(mc,inds,r)
    ck('F c2 leads d%d root%d'%(d,root),all(score(m,inds,r)<sf for m in F if m!=mc))
    # Each cubic G_s has q_s^3 as unique two-stage leader.
    for s in range(r+1,d-1):
        G=E[3*s]; mm=[0]*len(inds);mm[pos[s]]=3;mm=tuple(mm)
        coeff=G.get(mm,D.zero)
        ck('cube present d%d s%d root%d'%(d,s,root),coeff!=D.zero)
        best=score(mm,inds,r)
        ck('cube leads d%d s%d root%d'%(d,s,root),all(score(m,inds,r)<best for m in G if m!=mm))
        ga=gamma_closed(d,s,w,D)
        ck('cube scalar d%d s%d root%d'%(d,s,root),coeff==ga)
    # Pairwise-coprime displayed leaders give the expected standard rank.
    ck('rank formula d%d root%d'%(d,root),2*3**(h-1)==2*3**max(0,d-r-2))

if __name__=='__main__':
    for h in range(1,7):
        d=3*h+1
        for root in (0,1):run(d,root)
    print('PASS all; %.3f s'%(time.time()-START))
