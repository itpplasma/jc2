#!/usr/bin/env python3
"""Exact scalar/root and origin-row checks for R7-2; no Groebner basis.
Finite regressions check the identities; uniform proofs are in the note.
"""
from __future__ import annotations
import time
import sympy as s

START = time.monotonic()
Y = s.Symbol('y')
PASS = 0

def check(label: str, expr) -> None:
    global PASS
    if s.cancel(s.expand(expr)) != 0:
        raise AssertionError(f'{label}: {s.factor(expr)}')
    PASS += 1

def coeffs(expr, n: int):
    p = s.Poly(s.expand(expr), Y)
    return [p.nth(i) for i in range(n + 1)]

def conv(a, b, n):
    return sum(a[i] * b[n-i] for i in range(n+1))

def direct_E(q, A, b, m):
    B = m*q/4-b*Y/6
    return s.expand(6*(A-q*q/4+B)**2-4*Y*A*s.diff(A,Y)-6*B**2+b*Y*q*q)

def reconstructed_jets(q, T, b, m, order):
    C = coeffs(q*q-2*m*q+4*b*Y, order)
    t = coeffs(s.series(Y*T,Y,0,order+1).removeO(), order)
    a = [s.S(0)]*(order+1)
    for n in range(order+1):
        a[n] = s.expand(C[n]/4+2*sum(t[i]*a[n-i] for i in range(1,n+1)))
    return a

def row_oracle():
    m,b=s.symbols('m b')
    q=m+2*Y**2-3*Y**3+Y**4
    a=[-m*m/4,b,0]+list(s.symbols('a3:9'))
    A=sum(a[i]*Y**i for i in range(len(a)))
    C=q*q-2*m*q+4*b*Y
    L=3*q*q-3*m*q+2*b*Y
    e=coeffs(direct_E(q,A,b,m),8)
    aa=coeffs(A,8);ll=coeffs(L,8);qqcc=coeffs(q*q*C,8)
    for n in range(9):
        check(f'full E row {n}', e[n]-(6-2*n)*conv(aa,aa,n)+conv(aa,ll,n)-s.Rational(3,8)*qqcc[n])
    for mm in (0,2):
        for n in range(9):
            check(f'm={mm} row {n}', (e[n]-(6-2*n)*conv(aa,aa,n)+conv(aa,ll,n)-s.Rational(3,8)*qqcc[n]).subs(m,mm))

def root_moment_oracle():
    z=s.Symbol('z')
    for k, roots, contacts, simple in [
        (2,[(s.S(1),2),(s.S(-2),1),(s.I,1)],[0],[1]),
        (0,[(s.S(1),1),(s.S(2),1),(-s.Rational(2,3),1)],[0],[2]),
        (0,[(s.S(1),2),(-s.Rational(1,2),1)],[0],[])]:
        q=s.expand(Y**k*s.prod((Y-alpha)**e for alpha,e in roots))
        m=q.subs(Y,0); b=s.S(3)
        h=s.expand(q/Y**k); eta=h.subs(Y,0)
        v=[eta]
        for n in range(1,s.degree(h,Y)+3):
            v.append(s.expand(-sum(sum(e/alpha**r for alpha,e in roots)*v[n-r] for r in range(1,n+1))/n))
            check('root coefficient recurrence',v[n]-s.expand(h).coeff(Y,n))
        T=0; local=[]
        for idx in contacts:
            alpha,e=roots[idx]
            Q=s.div(q,(Y-alpha)**e,Y)[0]
            D=s.series(Q.subs(Y,alpha+z)**(-2),z,0,2*e).removeO().expand()
            G=s.series(1/((alpha+z)*Q.subs(Y,alpha+z)),z,0,e).removeO().expand()
            for r in range(1,2*e+1):
                tau=-s.Rational(2,3)*b*D.coeff(z,2*e-r)
                if r<=e: tau += m*G.coeff(z,e-r)
                if r==1: tau -= 2*e
                tau=s.simplify(tau)
                T += tau/(Y-alpha)**r
                local.append((alpha,r,tau))
        for idx in simple:
            alpha,_=roots[idx];T+=1/(Y-alpha)
            local.append((alpha,1,s.S(1)))
        tj=coeffs(s.series(T,Y,0,6).removeO(),5)
        for n in range(6):
            val=sum(tau*(-1)**r*s.binomial(n+r-1,n)/alpha**(n+r) for alpha,r,tau in local)
            check('principal-part origin moment',tj[n]-val)
        a=reconstructed_jets(q,T,b,m,7)
        A=sum(a[i]*Y**i for i in range(8))
        rr=coeffs(s.series(4*A*(1-2*Y*T)-(q*q-2*m*q+4*b*Y),Y,0,8).removeO(),7)
        for val in rr:check('both-strata reconstruction jet',val)

def linear_window_oracle():
    eta,v,t0,t1=s.symbols('eta v t0 t1')
    for k in (2,3,4):
        N=2*k-1; order=2*N+1; b=s.S(-3)
        q=Y**k*(eta+v*Y+sum(s.Rational((-1)**j,j+1)*Y**j for j in range(2,N)))
        T=Y**(N-1)*(t0+t1*Y+sum(s.Rational(j+2,j+1)*Y**j for j in range(2,N)))
        if k>2: q=q.subs({eta:2,v:3});T=T.subs({t0:4,t1:-2})
        a=reconstructed_jets(q,T,b,0,order)
        A=sum(a[i]*Y**i for i in range(order+1))
        ee=coeffs(direct_E(q,A,b,0),order)
        qs=coeffs(q*q,order);tt=coeffs(T,order)
        for r in range(N,2*N):
            expected=-b*((r+1)*qs[r+1]+4*b*(2*r-1)*tt[r-1])
            check('linear origin window',ee[r+2]-expected)
    v,a4=s.symbols('v a4')
    q=2*s.sqrt(15)*Y**2+v*Y**3+a4*Y**4
    T=4*Y**2/((Y-1)**2*(Y+1));b=s.S(-3)
    a=reconstructed_jets(q,T,b,0,6)
    A=sum(a[i]*Y**i for i in range(7))
    e6=direct_E(q,A,b,0).coeff(Y,6)
    check('degree-48 y^6 detector',e6-(60*s.sqrt(15)*v-1008))
    check('degree-48 fixed q3=0',e6.subs(v,0)+1008)

def controls():
    m=s.Symbol('m')
    q=Y**3+m
    check('b=0 d=3 family',direct_E(q,-q*q/4,0,m))
    for d in (3,4,7):
        for sign in (-1,1):
            theta=sign*s.sqrt(s.Rational(d,3));a=1/(4*(1-2*theta))
            check('both leading roots, b=0',direct_E(Y**d,a*Y**(2*d),0,0))
    if direct_E(Y**3,Y**6,0,0)==0:
        raise AssertionError('divisibility-only control was promoted')
    global PASS
    PASS+=1
    x,y=s.symbols('x y')
    def jac(p,q):return s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)
    p=x+y**3;q=y+p**2
    check('triangular out-of-class control',jac(p,q)-1)
    p=x*y;q=p**2
    check('zero-Jacobian out-of-class control',jac(p,q))
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    check('Abhyankar out-of-class control',jac(C,D)-C)

if __name__=='__main__':
    row_oracle();root_moment_oracle();linear_window_oracle();controls()
    elapsed=time.monotonic()-START
    assert elapsed<60, f'checker exceeded 60 seconds: {elapsed:.3f}'
    print(f'{PASS} PASS, 0 FAIL in {elapsed:.3f} s')
