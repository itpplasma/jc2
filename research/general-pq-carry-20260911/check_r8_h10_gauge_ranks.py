#!/usr/bin/env python3
"""Predictions fixed before running:
1. The complete difference-space counts at n=7 are N_7=1645.
2. On F=A(V), V in S_1, the composition-gauge defects are 3 at (2,7)
   and 4 at (3,7); rank(M)=1638, rank([M|-1])=1639 in both cases.
3. All-divisor formulas agree with direct integer/lattice enumeration.
4. The composition-parameter dimensions have codimension at least 96.
No huge Jacobian matrix is ranked: the upper bound is the cited centralizer
THEOREM. This checker audits the actual gauge vectors and the formula's
inputs independently at both marked calibrations and both algebraic roots.
"""
from __future__ import annotations
import math
import signal
import time
import sympy as S
import check_r8_h10_composition_strata as C

checks=0

def require(ok,label):
    global checks
    checks+=1
    if not bool(ok): raise AssertionError(label)

def N_by_rows(h):
    total=0
    for ell in range(-3*h,6*h+1):
        q=max(0,(ell+1)//2);v=max(0,3*ell-3*h)
        D=6*h+2*ell-q-v
        fixed={D}
        if ell>=h: fixed.add(0)
        total+=D+1-len(fixed)
    return total

def run():
    start=time.perf_counter()
    for family,m,n,expected in [('A',2,7,3),('B',3,7,4)]:
        V=tuple(p.set_domain(S.ZZ) for p in C.root_poly(family))
        q=(n-1)//m
        one=(S.Poly(1,C.x,C.y,domain=S.ZZ),S.Poly(0,C.x,C.y,domain=S.ZZ))
        vp=[one]
        for j in range(1,n): vp.append(C.mul(vp[-1],V))
        T=S.symbols('T')
        AA=T**m+5+(2*T if m==3 else 0)
        fp=[]
        for j in range(q+1):
            pair=(one[1],one[1])
            for (k,),cc in S.Poly(AA**j,T).terms():
                pair=C.add(pair,C.scale(vp[k],cc))
            fp.append(pair)
        for i in range(q+1):
            for j in range(q+1):
                entry=C.coeff(fp[j],18*m*i,30*m*i)
                if i==j: require(entry==(1,0),'actual unit gauge diagonal')
                if i>j: require(entry==(0,0),'actual triangular gauge zeros')
        for j,P in enumerate(vp):
            require(C.coeff(P,18*j,30*j)==(1,0),'actual generative-kernel leading term')
            for k in range(j+1,n):
                require(C.coeff(P,18*k,30*k)==(0,0),'generative-kernel independence')
        require(len(vp)-(q+1)==expected,'post-gauge defect at calibration')
        nv=N_by_rows(n)
        require(nv==1645,'complete G difference-space dimension')
        require(nv-len(vp)==1638,'centralizer rank formula at calibration')
        require(nv-len(vp)+1==1639,'source column rank at calibration')
        print('PASS actual marked gauge',family,(m,n),'kernel defect',expected,flush=True)
    T,Z=S.symbols('T Z')
    for m in (2,3):
        W=T+Z**2
        A=W**m+5+(2*W if m==3 else 0)
        for j in range(7):
            D=S.expand(S.diff(A,T)*S.diff(W**j,Z)-S.diff(A,Z)*S.diff(W**j,T))
            require(D==0,'composition centralizer vectors from definitions')
        G=T**3*Z+T*Z**2+Z
        factor=m*W**(m-1)+(2 if m==3 else 0)
        actual=S.diff(A,T)*S.diff(G,Z)-S.diff(A,Z)*S.diff(G,T)
        expected=factor*(S.diff(W,T)*S.diff(G,Z)-S.diff(W,Z)*S.diff(G,T))
        require(S.expand(actual-expected)==0,'source nonunit factor from definitions')
    for m in range(2,41):
        for d in S.divisors(m):
            r=m//d
            for family,n in [('A',4*m-1)]+([('B',(5*m-1)//2)] if m%2 else []):
                q=sum(1 for j in range(1,n+1) if m*j<n)
                jmax=sum(1 for j in range(1,n+1) if r*j<n)
                actual=jmax-q
                if family=='A': predicted=4*d-4 if d<m else 4*m-5
                else: predicted=(5*d-5)//2 if d<m else (5*m-7)//2
                require(actual==predicted,'all-divisor kernel formula')
                require(N_by_rows(n)==(69*n*n-13*n)//2,'full row-space count')
            if d>1:
                codim=N_by_rows(m)-N_by_rows(r)-(d-1)
                explicit=(d-1)*(r*(69*(d+1)*r-13)-2)//2
                require(codim==explicit and codim>=96,'composition codimension bound')
    require(N_by_rows(2)-N_by_rows(1)-1==96,'quadratic composite codimension')
    require(N_by_rows(3)-N_by_rows(1)-2==261,'cubic composite codimension')
    print(f'PASS {checks} checks in {time.perf_counter()-start:.3f} s')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45-second cap')))
    signal.alarm(45)
    run()
    signal.alarm(0)
