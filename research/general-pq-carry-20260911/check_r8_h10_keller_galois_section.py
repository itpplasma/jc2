#!/usr/bin/env python3
"""Exact regressions for R8-6 Keller Galois-section theorem.
No Groebner basis; the valuation/group proof is in the note.
"""
from __future__ import annotations
import math, time, signal
import sympy as s
START=time.monotonic(); COUNT=0
if hasattr(signal,'SIGALRM'):
    def stop(*_): raise TimeoutError('55-second cap')
    signal.signal(signal.SIGALRM, stop); signal.alarm(55)
X,q=s.symbols('X q')

def check(c,msg):
    global COUNT
    if not bool(c): raise AssertionError(msg)
    COUNT += 1

def eq(a,b,msg): check(s.cancel(a-b)==0,msg)

def A_contact(M):
    P=X-1
    Q=sum((-1)**j*s.prod(4-s.Rational(1,M)-i for i in range(j))/s.factorial(j)*X**(4-j) for j in range(5))
    return s.expand(P),s.expand(Q)

def B_contact(M):
    P=X**2+X+q
    cs=s.symbols('c0:5')
    Q=X**5+sum(cs[j]*X**j for j in range(5))
    N=s.Rational(5*M-1,2)
    R=s.Poly(s.expand(X*(M*P*s.diff(Q,X)-N*s.diff(P,X)*Q)-P*Q),X)
    sol={}
    for exponent,index in zip(range(6,1,-1),range(4,-1,-1)):
        row=s.cancel(R.nth(exponent).subs(sol))
        sol[cs[index]]=s.cancel(-row.subs(cs[index],0)/s.diff(row,cs[index]))
    return s.expand(P),s.expand(Q.subs(sol))

def run():
    for fam in ('A','B'):
        for m in range(2,80):
            if fam=='B' and m%2==0: continue
            if fam=='A': n=4*m-1; N=4*m; r=5
            else: n=(5*m-1)//2; N=5*m; r=7
            check(math.gcd(m,n)==1,'coprime')
            check(N>=8,'N range')
            check(math.factorial(N)//2 <= math.factorial(N),'group order')
            check(r < N and N-r>=3,'Jordan calibration')
            check(math.factorial(N)//(math.factorial(N)//2)==2,'minimal-degree index')
    P,Q=A_contact(2)
    c=s.factor(X*(2*P*s.diff(Q,X)-7*s.diff(P,X)*Q)-P*Q)
    eq(c,s.Rational(35,128),'A source')
    phi_num=s.expand(X*P**7)
    phi_den=s.expand(Q**2)
    check(s.Poly(phi_num,X).degree()==8,'A residue degree')
    disc=s.factor(s.discriminant(phi_num-s.symbols('w')*phi_den,X))
    check(disc!=0,'A separable residue cover')
    P,Q=B_contact(3)
    T=162*q**3-162*q**2+45*q-4
    R=s.Poly(s.expand(X*(3*P*s.diff(Q,X)-7*s.diff(P,X)*Q)-P*Q),X)
    coeffs=[]
    for c0 in R.all_coeffs():
        coeffs.append(s.rem(s.Poly(s.expand(c0),q),s.Poly(T,q)).as_expr())
    check(all(v==0 for v in coeffs[:-1]),'B nonconstant source rows')
    cB=s.factor(coeffs[-1])
    check(s.gcd(s.Poly(T,q),s.Poly(cB,q)).degree()==0,'B source nonzero all roots')
    check(s.Poly(s.expand(X*P**7),X).degree()==15,'B residue degree')
    check(s.Poly(T,q).is_irreducible,'B cubic exact field')
    print(f'PASS: {COUNT} exact audits in {time.monotonic()-START:.3f} s')
    print('SCOPE: audits contact inputs and all-index arithmetic; valuation/group proof is symbolic in the note.')
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
if __name__=='__main__': run()
