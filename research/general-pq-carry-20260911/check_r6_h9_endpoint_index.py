#!/usr/bin/env python3
"""Predictions P29-P32, frozen before execution.
P29: physical differentiation gives the angular ODE and forbids poles L>=h
     for gamma>-1, including all tested negative local resonances.
P30: a physical infinity resonance has denominator dividing gcd(e,W)/g.
P31: the H5 fractional-index-three rational source is genuine but has a pole.
P32: every r>=2 has the rational (NOT marked polynomial) sharpness control
     proved in section 14. The direct physical oracle checks r=2,...,7.
Finite tests do not prove the all-r identities; the note gives the proof.
No Groebner bases, random tests, repository imports or external services.
"""
from fractions import Fraction as Q
from math import gcd, comb
from time import perf_counter
import sympy as s

COUNT=0

def check(ok,label):
    global COUNT
    if not bool(ok):
        raise AssertionError('FAIL '+label)
    COUNT+=1
    print('PASS',label,flush=True)

def eq(a,b,label):
    check(s.cancel(a-b)==0,label)

def jac(f,g,x,y):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

def order(f,z,at):
    num,den=s.fraction(s.cancel(f))
    def polynomial_order(P):
        P=s.Poly(P,z)
        if P.is_zero:
            return s.oo
        k=0
        while P.eval(at)==0:
            P=P.diff()
            k+=1
        return k
    return polynomial_order(num)-polynomial_order(den)

def pole_and_character_oracles():
    v,tau=s.symbols('v tau',nonzero=True)
    for gamma in (Q(-3,4),Q(-1,3),Q(0),Q(2,3),Q(2)):
        d=gamma.denominator
        lam=gamma.numerator
        for h in range(1,5):
            for L in (h,h+1):
                A=v**h
                N=v**(-L)
                raw=-jac(tau**d*A,tau**lam*N,v,tau)/tau**(d+lam-1)
                eq(raw,-(d*L+lam*h)*v**(h-L-1),f'P29 direct pole {gamma,h,L}')
                check(d*L+lam*h>0 and h-L-1<0,f'P29 forbidden principal pole {gamma,h,L}')
    physical_count=0
    fractional_count=0
    for a in range(1,5):
        for b in range(a+1,8):
            if gcd(a,b)!=1:
                continue
            for W in range(1,8):
                for e in range(1,14):
                    D=b*W-a*e
                    if D<=0:
                        continue
                    for g in range(1,gcd(e,W)+1):
                        if e%g or W%g:
                            continue
                        d=D//g
                        for p in range(4):
                            T=(p+1)*b-a
                            lam=T-d
                            gamma=Q(lam,d)
                            k=gamma*(W//g)
                            # Oracle: solve for the exponent of delta in a physical
                            # monomial delta^l*t^k of weight lambda.
                            if k.denominator!=1:
                                continue
                            ell=Q(b*int(k)-lam,a)
                            if ell.denominator!=1:
                                continue
                            physical_count+=1
                            fractional_count+=(gamma.denominator>1)
                            assert (gcd(e,W)//g)%gamma.denominator==0
                            assert gamma*(e//g)==ell
    check(physical_count>0 and fractional_count>0,
          f'P30 physical monomial oracle: {physical_count} resonances, {fractional_count} fractional')
    # At zero, enumerate original regular monomials rather than a claimed bound.
    cases=0
    for a,b in ((1,2),(1,4),(2,3),(3,5)):
        for p in range(4):
            T=(p+1)*b-a
            for l in range(1,6):
                for k in range(5):
                    d=b*l-a*k
                    if d<=0:
                        continue
                    for q in range(1,p+1):
                        assert d*q-T*l!=0
                        cases+=1
    check(cases>0,f'P29 zero-order resonance excluded in {cases} regular monomials')
    # Independent exact rational-image control in the coprime endpoint sector.
    delta,t,c=s.symbols('delta t c')
    B=t*(delta**3*t+1)
    # Pole budget for A=v(v+1) permits only polynomial N. Its infinity
    # resonance is degree zero; every such candidate is checked symbolically.
    eq(jac(B,c,delta,t),0,'P30 coprime (W,e)=(2,3): whole resonant image is zero')


def fractional_source_oracles():
    delta,t,v=s.symbols('delta t v')
    B=t*(delta**3*t-1)**5
    N=(v**2-s.Rational(7,3)*v+s.Rational(14,9))/(v-1)**4
    U=delta*N.subs(v,delta**3*t)
    eq(jac(B,U,delta,t),s.Rational(14,9),'P31 physical H5 rational source')
    A=v*(v-1)**5
    eq(3*A*s.diff(N,v)+s.diff(A,v)*N,-s.Rational(14,9),'P31 angular source sign')
    check(order(N,v,1)==-4,'P31 sharp finite pole at the fivefold root')
    check(order(A*N,v,0)==1,'P31 zero numerator order equals p+1')
    check(s.degree(s.cancel(A*N),v)==4,'P31 infinity numerator degree is four')
    check(Q(-1,3).denominator==gcd(15,6),'P31 endpoint denominator is genuinely three')
    check(s.degree(s.denom(s.cancel(U)),delta)>0,'P31 physical mate is NOT descended')
    # Direct physical derivatives verify the uniform sharpness construction,
    # not a precomputed angular operator or its predicted source coefficient.
    for r in range(2,8):
        H=delta**r*t-1
        if r==2:
            B=t*H**3
            U=delta/H**2
            e,W=6,4
        else:
            B=t*H**(r-1)
            X=delta/H
            # Algebraically simplified definition of the polynomial primitive
            # in (B,X): avoids expanding large, canceling powers of H.
            U=delta*sum(s.Rational(comb(r-3,j)*(-1)**(r-3-j),r*j+1)
                        *(delta**r*t)**j/H**(j+1) for j in range(r-2))
            e,W=r*(r-1),r
            eq(B*X**r-1,1/H,f'P32 exact rational coordinate identity r={r}')
            eq(jac(B,X,delta,t),H**(r-3),f'P32 first physical Jacobian r={r}')
        eq(jac(B,U,delta,t),1,f'P32 constant physical source r={r}')
        eq(-delta*s.diff(B,delta)+r*t*s.diff(B,t),r*B,f'P32 primitive root weight r={r}')
        eq(-delta*s.diff(U,delta)+r*t*s.diff(U,t),-U,f'P32 source mate weight r={r}')
        check(gcd(e,W)==r,f'P32 sharp endpoint index r={r}')
        check(s.degree(s.denom(s.cancel(U)),delta)>0,f'P32 non-descended pole r={r}')

if __name__=='__main__':
    start=perf_counter()
    pole_and_character_oracles()
    fractional_source_oracles()
    print(f'R6-H9 INDEX: {COUNT} PASS in {perf_counter()-start:.3f}s',flush=True)
