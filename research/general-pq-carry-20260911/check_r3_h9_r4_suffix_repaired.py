#!/usr/bin/env python3
"""Plain-text replacement for the damaged R4 H9 checker suffix.

This is a reconstruction, not a claim of byte identity with the upload.
Predictions BEFORE the run:
P16: direct coordinate determinants preserve the stated source degree.
P17: critical positive angular support is a singleton for the sampled indices.
P18: changing source degree or dropping gcd(m,n)=1 admits genuine controls.
P20: independent endpoint and normal enumeration agree; the primary graph
     from (6,15) has only the terminal edge to (1,0).
P21: the two displayed secondary source faces really have rational mates.
P22: source contact at every reachable secondary vertex yields exactly
     n=4m-1, 2n=5m-1, or n=3m-1 as arithmetic alternatives.
P23: the degree-three/four critical angular recurrences have nonzero source.
The graphs are necessary filters, not existence tests or universal proofs.
No Groebner bases, random tests, or external dependencies except SymPy.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from time import perf_counter
import sympy as sp

COUNT = 0

def check(ok, label):
    global COUNT
    if not bool(ok):
        raise AssertionError('FAIL ' + label)
    COUNT += 1
    print('PASS', label)

def eq(a, b, label):
    check(sp.cancel(a-b) == 0, label)

def jac(f, g, x, y):
    return sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x)

@lru_cache(None)
def partitions(n, lo=1):
    if n == 0:
        return ((),)
    return tuple((j,)+r for j in range(lo,n+1)
                 for r in partitions(n-j,j))

def compositions(n):
    if n == 0:
        yield ()
        return
    for j in range(1,n+1):
        for r in compositions(n-j):
            yield (j,)+r

def edges_a(L,K,p):
    """Endpoint-first oracle, unordered multiplicity partitions."""
    out=set()
    for l in range(1,L):
        for k in range(K):
            w=Q(K-k,L-l)
            if w <= Q(1,p+1):
                continue
            a,b=w.denominator,w.numerator
            D=L*b-K*a
            T=(p+1)*b-a
            if D<=0 or (L-l)%a:
                continue
            N=Q(T*L,D)
            for part in partitions((L-l)//a):
                if any(T*r==D for r in part):
                    continue
                if p==0:
                    ok=(N.denominator==1 and N>=2 and (N-1)%a==0
                        and T*l!=D and 1+a*len(part)<=N)
                else:
                    if T*l==2*D:
                        continue
                    two=(a==1 and len(part)==1 and D==T*l and 2*D!=T*L)
                    high=(N.denominator==1 and N>=3 and (N-2)%a==0
                          and N>=(1 if T*l==D and a==1 else 2)+a*len(part))
                    ok=two or high
                if ok:
                    out.add((l,k,a,b,part))
    return out

def edges_b(L,K,p):
    """Primitive-normal-first oracle, ordered multiplicity compositions."""
    out=set()
    for a in range(1,L):
        for b in range(1,K+1):
            if gcd(a,b)!=1 or (p+1)*b<=a:
                continue
            D=L*b-K*a
            T=(p+1)*b-a
            if D<=0:
                continue
            for l in range(1,L):
                for k in range(K):
                    if b*l-a*k!=D or (L-l)%a:
                        continue
                    for roots in compositions((L-l)//a):
                        if any(D==T*r for r in roots):
                            continue
                        rcount=1+a*len(roots)
                        d,rem=divmod(T*L,D)
                        if p==0:
                            ok=(not rem and d>=rcount and d>=2
                                and (d-1)%a==0 and D!=T*l)
                        else:
                            if 2*D==T*l:
                                continue
                            small=(rcount==2 and D==T*l and 2*D!=T*L)
                            minzero=1 if D==T*l and a==1 else 2
                            large=(not rem and d>=3 and (d-2)%a==0
                                   and d>=minzero+rcount-1)
                            ok=small or large
                        if ok:
                            out.add((l,k,a,b,tuple(sorted(roots))))
    return out

def dfs_paths(L,K,p,previous=None):
    if (p+1)*K<=L:
        return {()}
    out=set()
    for l,k,a,b,part in edges_a(L,K,p):
        w=Q(b,a)
        if previous is not None and w>=previous:
            continue
        for tail in dfs_paths(l,k,p,w):
            out.add(((l,k,a,b),)+tail)
    return out

def bfs_paths(L,K,p):
    todo=[(L,K,None,())]
    out=set()
    while todo:
        l0,k0,previous,path=todo.pop(0)
        if (p+1)*k0<=l0:
            out.add(path)
            continue
        for l,k,a,b,part in edges_b(l0,k0,p):
            w=Q(b,a)
            if previous is None or w<previous:
                todo.append((l,k,w,path+((l,k,a,b),)))
    return out

def r4_checkpoint_1():
    u,t,z,tau,c=sp.symbols('u t z tau c', nonzero=True)
    for W in range(1,7):
        for l in range(1,W):
            a=W-l
            det=jac(tau**(-a),z*tau,z,tau)
            eq(det,a*tau**(-a),f'P16 determinant W={W}, l={l}')
            for p in (W-1,W):
                eq(c*(z*tau)**p*det,a*c*z**p*tau**(p-a),
                   f'P16 source W={W}, l={l}, p={p}')
            h=z**l*(z**a-1)
            eq(sp.rem(sp.diff(h,z),z**a-1,z),
               sp.rem(a*z**(l+a-1),z**a-1,z),f'P16 nonzero roots {W,l}')
    for m,n in ((2,3),(2,5),(3,4),(3,5),(5,7),(7,10)):
        for W in range(1,8):
            H=m+n-1
            a,b=H*W-1,H
            check(gcd(a,b)==1,f'P17 primitive critical normal {m,n,W}')
            for k in (m,n):
                terms=[i for i in range(1,k*W+1)
                       if (b*i-k)%a==0 and (b*i-k)//a>=0]
                check(terms==[k*W],f'P17 positive angular support {m,n,W,k}')
            eq((m+n)*(W*b-a),(W+1)*b-a,f'P17 source equality {m,n,W}')
    for W in range(1,5):
        A=u*t**W
        F=A**2+t
        G=A**3+sp.Rational(3,2)*A*t
        eq(jac(F,G,u,t),-sp.Rational(3,2)*t**(W+1),f'P18 source-degree control {W}')
        eq(jac(F,F**2+A,u,t),-t**W,f'P18 noncoprime control {W}')
        for k in (-2,-1,0,1,3):
            eq(jac(A**2,A**k,u,t),0,f'negative and constant kernels {W,k}')

def r4_checkpoint_2():
    for L,K,p in ((6,15,0),(5,12,0),(4,9,0),(3,6,0),(2,3,0),
                  (3,1,1),(3,2,1),(3,3,1),(3,4,1),(3,5,1),(2,3,1),(1,1,1)):
        check(edges_a(L,K,p)==edges_b(L,K,p),f'P20 independent graph {L,K,p}')
        check(dfs_paths(L,K,p)==bfs_paths(L,K,p),f'P20 independent paths {L,K,p}')
    check(dfs_paths(6,15,0)=={((1,0,1,3),)},'P20 primary terminal path')
    z,m=sp.symbols('z m')
    for H,D,lam,N,a,b,W,e,p in (
        (z*(z-1)**2,1,0,-1/(z-1),1,1,1,2,0),
        (z*(z**2-1),3,1,z,2,3,3,1,3)):
        actual=sp.cancel(D*H*sp.diff(N,z)-lam*sp.diff(H,z)*N)
        check(sp.cancel(actual/z).is_number and actual!=0,
              f'P21 genuine rational secondary source {W,e,p}')
        tau=sp.symbols('tau',nonzero=True)
        det=jac(tau**(-a),z*tau**b,z,tau)
        eq(det*(z*tau**b),a*z*tau**p,
           f'P21 full source pullback {W,e,p}')
        eq(D,W,f'P21 new pole degree {W,e,p}')
        eq(sp.diff(H,z,e).subs(z,1),
           (2 if e==2 else 2),f'P21 marked root multiplicity {W,e,p}')
    todo=[(3,r,None) for r in range(1,6)]
    vertices=set()
    while todo:
        L,K,prev=todo.pop()
        vertices.add((L,K))
        for l,k,a,b,part in edges_a(L,K,1):
            if prev is None or Q(b,a)<prev:
                todo.append((l,k,Q(b,a)))
    candidates={(K,L-K) for L,K in vertices if K>L}
    check(candidates=={(4,-1),(5,-2),(3,-1)},
          'P22 every reachable secondary contact alternative')
    n=sp.symbols('n')
    a,b=n-m,n
    eq(2*b-a,m+n,'P22 contact source weight')
    for L,K in ((3,4),(3,5),(2,3)):
        eq(L*b-K*a,K*m+(L-K)*n,f'P22 contact D equation {L,K}')
    check(all(K*2+(L-K)*3!=1 for L,K in ((3,4),(3,5),(2,3))),
          'P22 closed (2,3) control misses all three families')
    for d in (3,4):
        coeff={d:sp.S.One}
        for j in range(d,0,-1):
            coeff[j-1]=sp.cancel(-coeff[j]*(m*j-1)/(m*(d-j+1)))
        X=sp.symbols('X')
        P=X-1
        R=sum(coeff[j]*X**j for j in range(d+1))
        eq(X*(m*P*sp.diff(R,X)-(d*m-1)*R)-P*R,coeff[0],
           f'P23 symbolic critical recurrence degree {d}')
        for mm in (2,3,5):
            nn=d*mm-1
            a=nn-mm
            f=z*(z**a-1)
            g=z*R.subs({m:mm,X:z**a})
            eq(mm*f*sp.diff(g,z)-nn*sp.diff(f,z)*g,
               a*coeff[0].subs(m,mm)*z,f'P23 angular source {mm,nn}')
            check(coeff[0].subs(m,mm)!=0,f'P23 nonzero source {mm,nn}')

if __name__=='__main__':
    start=perf_counter()
    r4_checkpoint_1()
    r4_checkpoint_2()
    print(f'REPAIRED R4 SUFFIX: {COUNT} PASS in {perf_counter()-start:.3f}s')
