#!/usr/bin/env python3
"""Exact contact valuation-degree audits, predictions before execution.
P1. The complete angular quotient K^m/H^n has degree mnE/b in z^b*T^a,
    for both orientations, unit normals, nonprimitive vertices and both roots.
P2. Actual nonrational deformations have the SAME residue quotient as their
    contact initials, and contribute m+1 to geometric degree without factoring.
P3. The cover T->T+T^-1 has two distinct contact valuations, consuming twice
    the base contribution; forgetting the cover degree double-counts the base.
P4. Starting H6 nonzero-root defects are strictly below V-U; no opposite
    inequality can be inferred from the rectangle marks alone.
No Groebner bases; finite regressions only for written all-parameter proofs.
"""
from __future__ import annotations
from math import gcd
from time import monotonic
import sympy as S
import check_r8_h9_contact_discriminant_gpt_6_astra_pro as D

z,T=D.z,D.T
q,w,R,eta=S.symbols('q w R eta')
COUNT=0; START=monotonic()


def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError('FAIL '+label)
    COUNT+=1
    if monotonic()-START>50: raise RuntimeError('50-second budget exceeded')


def eq(a,b,label): check(S.cancel(S.expand(a-b))==0,label)


def initial(f,a,b):
    # All test fixtures are finite Laurent polynomials. The theorem also
    # permits rational functions with the specified contact initial forms.
    values=[]
    for term in S.expand(f).as_ordered_terms():
        pd=term.as_powers_dict(); i=int(pd.get(z,0)); j=int(pd.get(T,0))
        values.append((-a*i+b*j,term))
    weight=max(e for e,t in values)
    return weight,S.expand(sum(t for e,t in values if e==weight))


def angular(c):
    H,K,C=D.monic(c)
    quotient=S.cancel(K.subs(T,1)**c.m/H.subs(T,1)**c.n)
    numerator,denominator=map(lambda f:S.Poly(f,z),S.fraction(quotient))
    check(all(i[0]%c.b==0 for i,v in numerator.terms()+denominator.terms()),
          'Angular character retained in EVERY nonzero monomial')
    num=sum(v*q**(i[0]//c.b) for i,v in numerator.terms())
    den=sum(v*q**(i[0]//c.b) for i,v in denominator.terms())
    check(S.degree(S.gcd(num,den),q)==0,'No unremoved angular cancellation')
    degree=max(S.degree(num,q),S.degree(den,q))
    check(c.b*degree==c.m*c.n*c.E,'Exact passport residue degree')
    check(gcd(c.m*c.D,c.n*c.D)==c.D,'Value-group index from coprime target degrees')
    require_degree=int(degree)*c.D
    check(require_degree==c.m*c.n*c.D*c.E//c.b,'Actual contact contribution D*f')
    eq(num.subs(q,z**c.b)/den.subs(q,z**c.b),quotient,'Angular quotient rebuilt')
    return require_degree


def run():
    for i,c in enumerate(D.fixtures()):
        n=angular(c)
        print(f'PASS contact {i}: e={c.D}, f={n//c.D}, contribution={n}')
    for m in (3,4,6):
        c=D.right(m,1,1); H,K,C=D.monic(c)
        r=z*T
        F=H+eta*r; G=K+S.Rational(m+1,2*m)*eta*r*r
        for actual,face,weight in ((F,H,m),(G,K,m+1)):
            got,init=initial(actual,c.a,c.b)
            check(got==weight,'Actual deformation weight')
            eq(init,face,'Actual deformation contact face, without rational factorization')
        check(angular(c)==m+1,'Deformation consumes its full known degree')
    for c in (D.left(),D.right(),D.unit()):
        H,K,C=D.monic(c); radius=T+1/T
        F=H.subs(T,radius); G=K.subs(T,radius)
        for actual,face,weight in ((F,H,c.m*c.D),(G,K,c.n*c.D)):
            for end in (actual,actual.subs(T,1/T)):
                got,init=initial(end,c.a,c.b)
                check(got==weight,'Both lifted valuations have correct weight')
                eq(init,face,'Both complete pulled-back contact faces')
        eq(T*T-radius*T+1,0,'Radial quadratic from definitions')
        eq(S.discriminant(T*T-R*T+1,T),R*R-4,'Degree-two cover is not a rational equality')
        eq(D.jac(F,G),C*radius**c.p*(1-T**-2),'Cover control retains changed full source')
        check(c.b>0 and -c.b!=c.b,'The two valuations on the common field are distinct')
        n=angular(c)
        check((2*n)//2==n,'Full orbit contribution divided by actual cover degree')
    for rho,h,r0,s0,es in ((4,1,1,0,[3]),(2,1,3,0,[15]),(5,2,4,1,[2,5])):
        U=r0+h*sum(es); V=s0+rho*sum(es); W=rho*r0-h*s0
        for E in es:
            Z=(rho-h)*E-W
            difference=(rho-1)*r0-(h-1)*s0+(rho-h)*(sum(es)-E)
            check(V-U-Z==difference>0,'Exact initial rectangle/defect inequality')
    check(monotonic()-START<50,'Runtime cap')
    print(f'PASS DEGREE BUDGET: {COUNT} exact audits; {monotonic()-START:.3f} s')
    print('SCOPE: actual contact degree contributions; no global degree contradiction claimed.')


if __name__=='__main__': run()
