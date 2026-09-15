#!/usr/bin/env python3
"""R7-H9 contact checkpoint; exact regressions, not a universal proof.
Predictions frozen before first execution:
P1: every nonzero constant-delta source monomial at a contact has
    kF+kG=1, i+j=p+1, D<=p and gcd(D,b)=1.
P2: orientation (1,0) forces b|n; (0,1) forces b|m.
P3: gcd(W,E)>p and the toric-root descended faces have no source slot.
P4: for ALL d,m in the stated family, the full physical polynomial
    contact control has Jacobian -q0*t (never an H6 marked solution).
P5 (corrected): b=1 permits both minimum delta orders zero; it breaks
    the orientation assertion, NOT the bound D<=p. Retain the control.
No Groebner bases. Hard cap 55 seconds. Independent oracle: derivatives
and enumerated monomial source slots, not a test of the theorem's formula.
"""
from __future__ import annotations
import math
import signal
import time
import sympy as s
START=time.monotonic(); COUNT=0

def check(test: bool, label: str) -> None:
    global COUNT
    if not test:
        raise AssertionError('FAIL: '+label)
    COUNT+=1

def jac(F,G,x,t):
    return s.expand(s.diff(F,x)*s.diff(G,t)-s.diff(F,t)*s.diff(G,x))

def source_oracle() -> None:
    tested=slots=0
    for a in range(1,7):
      for b in range(1,9):
       if math.gcd(a,b)!=1: continue
       for W in range(1,7):
        for E in range(0,10):
         D=b*W-a*E
         if D<=0: continue
         for m in range(2,5):
          for n in range(m+1,9):
           if math.gcd(m,n)!=1: continue
           numer=(m+n)*D+a-b
           if numer<0 or numer%b: continue
           p=numer//b
           if p>10: continue
           tested+=1
           F=[(k,i) for i in range(1,m*W+1)
              for k in range(m*E+1) if b*i-a*k==m*D]
           G=[(k,j) for j in range(1,n*W+1)
              for k in range(n*E+1) if b*j-a*k==n*D]
           possible=[]
           for k,i in F:
            for l,j in G:
             # Direct monomial differentiation, including zero determinants.
             coeff=k*j-i*l
             if coeff and k+l-1==0 and i+j-1==p:
              possible.append((k,i,l,j))
           if math.gcd(W,E)>p:
            check(not possible,'gcd contact exclusion')
           for k,i,l,j in possible:
            slots+=1
            check(k+l==1 and i+j==p+1,'source orders')
            check(D<=p and math.gcd(D,b)==1,'contact index bound')
            check((k==1 and n%b==0 and j==n*D//b)
                  or (l==1 and m%b==0 and i==m*D//b),'orientation')
            Z=(p+1)*E-W
            check(Z>0 and Z%D==0,'vertex divisibility')
            check(b*Z==D*((m+n)*E-1),'vertex equality')
           # At u=0 all positive spectral rows of a descended polynomial
           # have positive u exponent. No such pair can hit u^0.
           descendedF=[(k,i) for k,i in F if k>=1]
           descendedG=[(k,j) for k,j in G if k>=1]
           check(all(k+l-1>0 for k,i in descendedF
                     for l,j in descendedG),'toric-root source slot')
    check(tested>100 and slots>0,'oracle nonvacuity')
    print(f'PASS: independent contact-source oracle; {tested} faces, {slots} source slots')

def actual_controls() -> None:
    x,t=s.symbols('x t')
    for m in range(2,5):
      for d in range(2,7):
        n=d*m-1; a=n-m
        q=[s.Integer(0)]*(d+1); q[d]=s.Integer(1)
        for j in range(d,0,-1):
            q[j-1]=-q[j]*s.Rational(m*j-1,m*(d-j+1))
        F=x**(d*m)*t**((d-1)*m)-x*t
        G=sum(q[j]*x**(n*j)*t**(1+a*j) for j in range(d+1))
        check(jac(F,G,x,t)==-q[0]*t,f'physical family m={m}, d={d}')
        check(q[0]!=0,'source scalar not zero')
        check(s.Poly(G,t).degree()==n*(d-1),'G top degree')
        check(s.Poly(F,t).degree()==m*(d-1),'F top degree')
        check(s.expand(G.subs(x,0))==q[0]*t,'forbidden toric source term')
    # b=1,a=2,W=3,E=1,m=2,n=3,D=1,p=6. Both full
    # homogeneous faces have minimum delta order zero, with correct tops.
    Z=x*t**2+1
    F=t**2*(Z**2+1)
    G=t**3*(Z**3+s.Rational(3,2)*Z)
    check(jac(F,G,x,t)==-3*t**6,'b=1 zero-order cancellation control')
    check(F.subs(x,0)!=0 and G.subs(x,0)!=0,'both minima zero')
    check(s.Poly(F,t).degree()==6 and s.Poly(G,t).degree()==9,'control common tops')
    print('PASS: direct physical contact families and b=1 control')

def main() -> None:
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
        signal.alarm(55)
    source_oracle(); actual_controls()
    print(f'PASS: {COUNT} exact checks in {time.monotonic()-START:.3f}s; NO UNIVERSAL EMPTINESS CLAIM')
if __name__=='__main__': main()
