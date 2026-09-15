#!/usr/bin/env python3
"""Definition-based checks for the valuative contact theorem (<60 seconds).
Predictions fixed before execution:
V1: Euler elimination identities hold for every constructed full contact.
V2: No radial-pole valuation has both evaluated components regular, including
    resonant leading roots and an identically zero component.
V3: Direct rational differentiation satisfies ord J >= ord U+ord V-1.
V4: A ramified polynomial cover can have the right source and still fail deck
    descent; a rational plane pullback can have J=1 and still have poles.
Finite tests are regression oracles, not the all-parameter proof.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd
from time import monotonic
import sympy as S

x,y,z,t,s,B = S.symbols('x y z T s B')
START=monotonic()
COUNT=0


def require(ok, label: str):
    global COUNT
    if not bool(ok):
        raise AssertionError('FAIL '+label)
    COUNT+=1
    if monotonic()-START>50:
        raise RuntimeError('50-second internal budget exceeded')


def equal(actual, expected, label: str):
    require(S.cancel(S.expand(actual-expected))==0,label)


def jac(f,g,a=x,b=y):
    return S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a)


def order(f, var=s):
    f=S.cancel(f)
    if f==0:
        return S.oo
    num,den=S.fraction(f)
    def val(poly):
        return min(k[0] for k,c in S.Poly(poly,var).terms() if c!=0)
    return val(num)-val(den)


@dataclass(frozen=True)
class Contact:
    H: S.Expr
    K: S.Expr
    m: int
    n: int
    E: int
    W: int
    a: int
    b: int
    D: int
    p: int
    C: S.Expr


def family(p=1,m=2,E=2):
    if min(p,m-1,E-1)<1 or gcd(p,m)!=1:
        raise ValueError('invalid contact-family parameters')
    b=m*E-1; a=b-m; n=p*b
    X=z**b*t**a
    coeff=[S.Integer(1)]
    for k in range(1,p*E+1):
        coeff.append(coeff[-1]*S.Rational(m*(p*E-k+1),m*k-p))
    return Contact(z*t*(1+X),t**p*sum(c*X**k for k,c in enumerate(coeff)),
                   m,n,E,E-1,a,b,1,p,S.Integer(p))


def unit(a=2):
    v=z*t**a+1
    return Contact(t**2*(v*v+1),t**3*(v**3+S.Rational(3,2)*v),
                   2,3,1,a+1,a,1,1,a+4,S.Integer(-3))


def fixtures():
    out=[family(),family(2,3,2),family(3,2,2),unit(),unit(10)]
    for sign in [-1,1]:
        beta=(6+sign*S.sqrt(6))/18
        c0=S.Rational(4,3)
        d0=S.Rational(2,9)+S.Rational(4,3)*beta
        e0=-S.Rational(4,81)+S.Rational(4,9)*beta
        H=z**9*t**3+z**5*t**2+beta*z*t
        K=z**12*t**4+c0*z**8*t**3+d0*z**4*t**2+e0*t
        out.append(Contact(H,K,3,4,3,1,1,4,1,1,beta*e0))
    return out


def contact_checks():
    for c in fixtures():
        H,K=c.H,c.K
        equal(jac(H,K,z,t),c.C*t**c.p,'full physical contact source')
        equal(-c.a*z*S.diff(H,z)+c.b*t*S.diff(H,t),c.m*c.D*H,'Euler H')
        equal(-c.a*z*S.diff(K,z)+c.b*t*S.diff(K,t),c.n*c.D*K,'Euler K')
        equal(c.m*c.D*H*S.diff(K,t)-c.n*c.D*K*S.diff(H,t),
              -c.a*c.C*z*t**c.p,'first Euler cancellation identity')
        equal(c.n*c.D*K*S.diff(H,z)-c.m*c.D*H*S.diff(K,z),
              c.b*c.C*t**(c.p+1),'second Euler cancellation identity')
        Z=(c.p+1)*c.E-c.W
        zero_rows=[]
        for poly,l in [(H,c.m),(K,c.n)]:
            row=S.expand(poly).coeff(z,0)
            if row!=0:
                j=S.degree(row,t)
                require(j>0 and c.b*j==l*c.D,'zero-order row weight')
                require(Z>j*c.E>=c.E,'strong component-dependent budget')
                zero_rows.append(j)
        require(bool(zero_rows),'an angular order-zero component is retained')
    print('PASS V1: full sources, Euler identities and strong budgets')


def pole_checks():
    for c in [family(),family(2,3,2),unit(2)]:
        for rr in range(-2,6):
            for ss in [-2,-1]:
                U=2*s**rr; V=s**ss
                HH=c.H.subs({z:U,t:V},simultaneous=True)
                KK=c.K.subs({z:U,t:V},simultaneous=True)
                require(min(order(HH),order(KK))<0,'radial pole cannot cancel twice')
        # L=0 at an exact root of H: K must still be polar.
        beta=-1 if c.b>1 else -1+S.I
        HH=c.H.subs({z:beta*s**c.a,t:s**(-c.b)},simultaneous=True)
        KK=c.K.subs({z:beta*s**c.a,t:s**(-c.b)},simultaneous=True)
        if c.b>1:
            # These fixtures have odd b and angular root X=-1.
            equal(HH,0,'resonant H vanishes identically')
        else:
            equal(HH,0,'unit-normal H-zero stratum')
        require(order(KK)<0,'other component is still polar')
    c=unit(2)
    HH=c.H.subs({z:-s**c.a,t:s**(-c.b)},simultaneous=True)
    KK=c.K.subs({z:-s**c.a,t:s**(-c.b)},simultaneous=True)
    equal(KK,0,'unit-normal K-zero stratum')
    require(order(HH)<0,'H polar on K-zero stratum')
    print('PASS V2: all pole signs and both exact component-zero resonances')


def differential_checks():
    # Full derivatives, with units depending on BOTH variables. Leading df
    # cancellation is not built into the expected expression.
    u0=(1+x*y)/(1+y)
    v0=(2+x+y)/(1+2*y)
    for rr in range(-3,4):
        for ss in range(-3,4):
            U=y**rr*u0; V=y**ss*v0
            JJ=jac(U,V)
            require(order(JJ,y)>=rr+ss-1,'differential valuation budget')
    # Positive characteristic would invalidate the source/depression steps;
    # this checker operates over QQ and exact algebraic extensions only.
    print('PASS V3: direct two-variable differential valuation tests')


def hostile_new_checks():
    c=family()
    F=c.H.subs({z:2*x,t:s},simultaneous=True)
    G=c.K.subs({z:2*x,t:s},simultaneous=True)
    equal(jac(F,G,x,s),2*s,'ramified cover has exact nonunit source')
    require(S.Poly(F,x,s) is not None and S.Poly(G,x,s) is not None,
            'cover pair is polynomial in x,s')
    require(S.expand(F.subs(s,-s)-F)!=0,'cover pair fails deck descent')
    F=c.H.subs({z:x/y,t:y},simultaneous=True)
    G=c.K.subs({z:x/y,t:y},simultaneous=True)
    equal(jac(F,G),1,'rational plane control has unit source')
    require(order(F,y)<0 and order(G,y)<0,'rational plane control has poles')
    # A real automorphism is never called a counterexample to the theorem:
    # it does not come with a contact factorization.
    P=x+y**4; Q=y+P**3
    equal(jac(P,Q),1,'automorphism retained')
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    equal(jac(C,D),C,'Abhyankar variable source retained')
    equal(jac((x+y*y)**2,(x+y*y)**3),0,'zero-source composition retained')
    print('PASS V4: ramification, deck descent, poles and named basic controls')


def run():
    for f in [contact_checks,pole_checks,differential_checks,hostile_new_checks]:
        f()
    print(f'PASS VALUATIVE: {COUNT} exact audits; {monotonic()-START:.3f} s')
    print('SCOPE: rational contact pullbacks excluded; universal H9 not asserted.')


if __name__=='__main__':
    run()
