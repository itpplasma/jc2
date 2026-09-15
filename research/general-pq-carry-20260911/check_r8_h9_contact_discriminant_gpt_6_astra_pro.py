#!/usr/bin/env python3
"""R8-5 contact discriminant jet: definition-based regression checker.
Predictions recorded before the first run:
P1. For monic top contacts, K**m-H**n has highest (z,T) exponent
    ((mn-m-n)E+1, (mn-m-n)W+p+1) and coefficient C/Z.
P2. At the primitive escape valuation (-W/g,E/g), the same polynomial
    has order Z/g, with the monomial coefficient in Proposition D2.
P3. Both minimum-z orientations, both quadratic contact roots, unit normals,
    a>b, nonprimitive incoming vertices, and zero interior rows survive.
P4. Contact degree D*mn*E/b is integral and exceeds Z; no finite tests
    promote the all-parameter proofs. No Groebner bases or external imports.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd
from time import monotonic
import sympy as S

z,T,q,tau,B=S.symbols('z T q tau B')
START=monotonic(); CHECKS=0


def require(value, label):
    global CHECKS
    if not bool(value):
        raise AssertionError('FAIL: '+label)
    CHECKS+=1
    if monotonic()-START>50:
        raise RuntimeError('Internal 50-second budget exceeded')


def eq(a,b,label):
    require(S.expand(a-b)==0 or S.cancel(S.expand(a-b))==0,label)


def jac(f,g,x=z,y=T):
    return S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x)


@dataclass(frozen=True)
class Contact:
    H:S.Expr; K:S.Expr
    m:int; n:int; E:int; W:int; a:int; b:int; D:int; p:int
    C:S.Expr


def left(p=1,m=2,E=2):
    if p<1 or m<2 or E<2 or gcd(p,m)!=1:
        raise ValueError('Invalid left-contact parameters')
    b=m*E-1; a=b-m; n=p*b
    X=z**b*T**a
    coeff=[S.Integer(1)]
    for k in range(1,p*E+1):
        coeff.append(coeff[-1]*S.Rational(m*(p*E-k+1),m*k-p))
    return Contact(z*T*(1+X),T**p*sum(c*X**k for k,c in enumerate(coeff)),
                   m,n,E,E-1,a,b,1,p,S.Integer(p))


def right(m=2,degree=1,W=1):
    n=m*degree+1; p=degree+W; a=m*W-1; b=m
    X=z**b*T**a
    coeff=[S.Integer(1)]
    for k in range(1,degree+1):
        coeff.append(coeff[-1]*S.Rational(m*(degree-k+1),m*k+1))
    return Contact(T*(1+X),z*T**p*sum(c*X**k for k,c in enumerate(coeff)),
                   m,n,1,W,a,b,1,p,-S.Integer(1))


def unit(a=1,shift=0):
    X=z*T**a+shift
    return Contact(T**2*(X**2+1),T**3*(X**3+S.Rational(3,2)*X),
                   2,3,1,a+1,a,1,1,a+4,-S.Integer(3))


def ramify(c,r):
    h=gcd(c.b,r*c.a)
    return Contact(c.H.subs(T,T**r),c.K.subs(T,T**r),c.m,c.n,c.E,r*c.W,
                   r*c.a//h,c.b//h,r*c.D//h,r*(c.p+1)-1,r*c.C)


def fixtures():
    out=[left(),left(2,3,2),left(1,2,3),right(),right(2,2,3),
         unit(),unit(10),unit(2,1),ramify(left(),2),ramify(left(),3)]
    for sign in (-1,1):
        beta=(6+sign*S.sqrt(6))/18
        d=S.Rational(2,9)+4*beta/3; e=-S.Rational(4,81)+4*beta/9
        H=z**9*T**3+z**5*T**2+beta*z*T
        K=z**12*T**4+S.Rational(4,3)*z**8*T**3+d*z**4*T**2+e*T
        out.append(Contact(H,K,3,4,3,1,1,4,1,1,beta*e))
    return out


def monic(c):
    hp=S.Poly(S.expand(c.H),z,T); kp=S.Poly(S.expand(c.K),z,T)
    hc=hp.coeff_monomial(z**(c.m*c.E)*T**(c.m*c.W))
    kc=kp.coeff_monomial(z**(c.n*c.E)*T**(c.n*c.W))
    return S.expand(c.H/hc),S.expand(c.K/kc),S.simplify(c.C/(hc*kc))


def bezout(E,W):
    g=gcd(E,W); A=E//g; B0=W//g
    r=0 if A==1 else (-pow(B0,-1,A))%A
    s=(1+B0*r)//A
    require(A*s-B0*r==1,'Unimodular toric exponents')
    return g,A,B0,r,s


def run():
    zero_choices=set(); nonprimitive=False
    for idx,c in enumerate(fixtures()):
        H,K,C=monic(c)
        eq(jac(H,K),C*T**c.p,f'{idx}: full Jacobian from definitions')
        eq(-c.a*z*S.diff(H,z)+c.b*T*S.diff(H,T),c.m*c.D*H,'Euler H')
        eq(-c.a*z*S.diff(K,z)+c.b*T*S.diff(K,T),c.n*c.D*K,'Euler K')
        Z=(c.p+1)*c.E-c.W
        for l,F in ((c.m,H),(c.n,K)):
            row=S.expand(F).coeff(z,0)
            if row!=0:
                j=int(S.degree(row,T)); zero_choices.add(l==c.m)
                require(Z>j*c.E>=c.E,'All zero-order component choices')
        defect=S.Poly(S.expand(K**c.m-H**c.n),z,T)
        # Highest exponents and coefficients are computed, not supplied.
        terms=[(ij,S.simplify(v)) for ij,v in defect.terms() if S.simplify(v)!=0]
        (L,J),value=max(terms,key=lambda item:item[0][0])
        expected_L=(c.m*c.n-c.m-c.n)*c.E+1
        expected_J=(c.m*c.n-c.m-c.n)*c.W+c.p+1
        require((L,J)==(expected_L,expected_J),'Exact binomial-defect vertex')
        eq(value,C/Z,'Exact first nonzero defect coefficient')
        require(all(c.b*j-c.a*i==c.m*c.n*c.D for (i,j),v in terms),
                'All surviving defect monomials have the exact weight')
        g,A,B0,r,s=bezout(c.E,c.W); nonprimitive|=(g>1)
        valuation=min(-B0*i+A*j for (i,j),v in terms)
        require(valuation==Z//g and Z%g==0 and valuation>1,'Escape ramification order')
        leading=sum(v*q**(s*i-r*j) for (i,j),v in terms if -B0*i+A*j==valuation)
        eq(leading,C/S.Integer(Z)*q**(g*(c.m*c.n-c.m-c.n)+s-(c.p+1)*r),
           'Toric jet including its nonzero residue coefficient')
        require((c.D*c.m*c.n*c.E)%c.b==0,'Integral contact-field degree')
        require(c.D*c.m*c.n*c.E//c.b>Z,'Unramified sheets remain over the branch curve')
        print(f'PASS contact {idx}: (m,n,E,W,p)=({c.m},{c.n},{c.E},{c.W},{c.p}); '
              f'defect=({L},{J}); e={valuation}; residue degree={g}')
    require(zero_choices=={False,True},'Both order-zero component orientations tested')
    require(nonprimitive,'Nonprimitive incoming vertex tested')
    for c in (left(),right(),unit()):
        H,K,C=monic(c); g,A,B0,r,s=bezout(c.E,c.W)
        U=q**s*tau**(-B0); V=q**(-r)*tau**A
        eq(jac(U,V,q,tau),q**(s-r-1)*tau**(A-B0-1),'Direct toric determinant')
        F=H.subs({z:U,T:V},simultaneous=True)
        G=K.subs({z:U,T:V},simultaneous=True)
        eq(jac(F,G,q,tau),C*q**(s-(c.p+1)*r-1)*tau**(((c.p+1)*c.E-c.W)//g-1),
           'Full transformed Jacobian, no stored residual')
    require(monotonic()-START<50,'Runtime below fifty seconds')
    print(f'PASS DISCRIMINANT: {CHECKS} exact audits; {monotonic()-START:.3f} s')
    print('SCOPE: regression checks for written AUTHOR PROOFS, not universal H9.')


if __name__=='__main__':
    run()
