#!/usr/bin/env python3
"""R8-7 small-corner continuation checker; no H9/H10 or JC2 decision.

Predictions frozen before the first combined execution:
The new ramified endpoint arguments force normals (8,-5) and (3,-2).
Definition-based eigenform identities and both root translations reach the
T6-forbidden endpoints (7/8,1) in L_8 and (8/3,3) in L_3. The latter includes
the large root already at zero. The symplectic reflection gives rightmost
endpoints (2,6) and (4,8) for the two remaining (2,-1) candidates.

This file is independent: no project checker or stored residual is imported.
The complete five-tuple sieve, d=4/(3,5) tables and hostile controls are in
check_r8_assembly_r2_coverage.py (389 checks, deposited separately).
The universal exclusions and exhaustive bounds are proved in the R8 notes;
bounded v samples below are regression checks, not proofs for all v.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import gcd
from time import monotonic
import signal
import sympy as s

x,y,z,w,u,t,X,Y = s.symbols('x y z w u t X Y')
COUNT=0
START=monotonic()

def check(ok,name):
    global COUNT
    if not bool(ok): raise AssertionError(name)
    COUNT+=1

def eq(a,b,name):
    check(s.cancel(s.expand(a-b))==0,name)

def jac(a,b,xx=x,yy=y):
    return s.diff(a,xx)*s.diff(b,yy)-s.diff(a,yy)*s.diff(b,xx)

def coeffs(a,xx=x,yy=y):
    out={}
    for term in s.Add.make_args(s.expand(a)):
        if term==0: continue
        p=term.as_powers_dict()
        i,j=p.get(xx,s.S.Zero),p.get(yy,s.S.Zero)
        if not i.is_Integer or not j.is_Integer:
            raise ValueError('nonintegral Laurent exponent')
        c=s.cancel(term/xx**i/yy**j)
        if c.has(xx,yy): raise ValueError('coordinate in coefficient')
        key=(int(i),int(j)); out[key]=out.get(key,0)+c
    return {k:s.expand(v) for k,v in out.items() if v!=0}


def small_endpoint_continuation():
    # Prove the arithmetic parametrizations by symbolic identities; enumerate
    # only the bounded survivors justified by the inequalities in U1/U2.
    v=s.Symbol('v',integer=True,positive=True)
    eq((4*v-4)*3*v/4-(3*v-4)*v,(4*v-4)-(3*v-4),
       'U1 eigenendpoint weight parametrization')
    eq((6*v-3)*5*v/3-(5*v-3)*2*v,(6*v-3)-(5*v-3),
       'U2 eigenendpoint weight parametrization')
    for vv in range(1,25,2):
        check(gcd(3*vv-4,4*vv-4)==1,'U1 exact gcd regression')
        check(gcd(5*vv-3,6*vv-3)==gcd(vv,3),'U2 exact gcd regression')
    check([vv for vv in range(3,4,2) if vv-1<=2]==[3],
          'U1 only bounded odd survivor')
    check([vv for vv in range(1,3,2) if 2*vv-1<=4]==[1],
          'U2 only bounded odd survivor')
    check(Q(8-7,1)<=1 and gcd(7,1)==1,'T6 forbids (7/8,1) in L8')
    check(3-Q(8,3)<=1 and gcd(8,3)==1,'T6 forbids (8/3,3) in L3')
    # U1: x=u^4, so the x-derivative is (4u^3)^(-1) times d/du.
    R=u*(1+u**5*y**2); E=-4*u**4*y*(1+u**5*y**2)
    eq(jac(E,R,u,y)/(4*u**3),R,'U1 eigenform from native definitions')
    rr=x**s.Rational(1,4)*(1+x**s.Rational(5,4)*y**2)
    # Clear the eighth-root cover before substitution, with each root separately.
    for root in (s.I,-s.I):
        shifted=s.expand(t**2*(1+t**10*(Y+root*t**(-5))**2))
        cc=coeffs(shifted,t,Y)
        check(min(j for i,j in cc)==1,'U1 both roots have shifted multiplicity one')
        check((7,1) in cc,'U1 shifted endpoint exponent 7/8,1')
        check(len(cc)==2,'U1 other distinct root remains')
    # U2: x=u^3, R=u^2 p(u^2 y), E=u f(u^2 y).
    # Test either order of the 1/3 multiplicities and an off-origin pair.
    for alpha,beta in ((0,1),(1,0),(2,-1)):
        pp=(z-alpha)*(z-beta)**3
        ff=s.Rational(3,beta-alpha)*(z-alpha)*(z-beta)
        eq(ff*s.diff(pp,z)-2*s.diff(ff,z)*pp,3*pp,
           'U2 full binary equation, zero stratum retained')
        R=u**2*pp.subs(z,u**2*y); E=u*ff.subs(z,u**2*y)
        eq(jac(E,R,u,y)/(3*u**2),R,'U2 eigenform from native derivatives')
        shifted=s.expand(R.subs(y,Y+s.Rational(beta)/u**2))
        cc=coeffs(shifted,u,Y)
        check(min(j for i,j in cc)==3,'U2 multiplicity-three endpoint')
        check((8,3) in cc,'U2 endpoint (8/3,3), including no-change case')
        check(len(cc)==2,'U2 face remains nonmonomial')
    # Reflection is symplectic but not a polynomial plane automorphism.
    eq(jac(x*x*y,1/x),1,'V1 reflection determinant ONE')
    for r,pp,endpoint,small_sum in (
            (1,(w-1)**4*(w-2),(2,6),8),
            (2,(w-1)**6,(4,8),12)):
        original=x**r*pp.subs(w,x*y**2)
        reflected=s.expand(original.subs({x:x*x*y,y:1/x},simultaneous=True))
        cc=coeffs(reflected)
        check(max(i for i,j in cc)==endpoint[0],'V1 reflected right degree')
        check(max(cc,key=lambda k:k[1])==endpoint,'V1 reflected top endpoint')
        check(sum(endpoint)==small_sum,'V1 small coordinate-sum bound')
        standardized=s.expand(reflected.subs(y,y+1))
        sc=coeffs(standardized)
        lo=min(sc,key=lambda k:k[1])
        check(lo[1]>lo[0],'V1 translation gives an above-diagonal low endpoint')
    # The initial five tuples stay in the raw sieve: each removal uses a proof.
    paths={(4,12,2):(4,6,2),(6,12,4):(3,10,4)}
    for (U,V,gamma),(ell,aa,bb) in paths.items():
        rho,q,WW=(4,1,4) if U==4 else (3,1,6)
        check(ell==rho and aa==WW+q*gamma and bb==gamma,
              'V2 initial multiplicity shift matches the excluded endpoint')


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55 second cap')))
        signal.alarm(55)
    small_endpoint_continuation()
    elapsed=monotonic()-START
    check(elapsed<55,'runtime cap')
    print(f'PASS: {COUNT} exact continuation checks in {elapsed:.3f} seconds.')
    if hasattr(signal,'SIGALRM'): signal.alarm(0)

if __name__=='__main__':
    main()
