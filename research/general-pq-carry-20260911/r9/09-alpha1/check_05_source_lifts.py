#!/usr/bin/env python3
"""Predictions frozen before execution.
P1: direct linearized brackets give s*chi*r**(s-1) and its v multiple.
P2: every nonzero lift monomial is in the COMPLETE strict untied envelope.
P3: the note-03 leading v-row monomial has deficit R, not ell*R.
P4: all translation-source radial denominators C-B*(k+l)-k are positive.
These checks are regressions; the all-parameter proof is in note 05.
"""
import math
import sympy as sp
r,v,z=sp.symbols('r v z')
count=0

def check(ok, message):
    global count
    if not bool(ok):
        raise AssertionError(message)
    count += 1

def jac(f,g):
    return sp.expand(sp.diff(f,r)*sp.diff(g,v)-sp.diff(f,v)*sp.diff(g,r))

# Two exact actual profiles. Reconstruct G by binomial coefficients,
# then differentiate rather than assuming the profile's Jacobian.
B=3; s=1; Q=2; P=1; R=7; m=5; n=7
for x in [sp.Rational(1,5),sp.Rational(2,5)]:
    A=1+z+x*z*z
    gp=sp.expand(sum(sp.binomial(sp.Rational(n,m),j)*(A-1)**j for j in range(4)))
    fc=[1,1,x]
    gc=[gp.coeff(z,j) for j in range(4)]
    F=sum(fc[j]*r**(m-Q*j)*v**(B*m-R*j) for j in range(3))
    G=sum(gc[j]*r**(n-Q*j)*v**(B*n-R*j) for j in range(4))
    J=jac(F,G); chi=sp.expand(J).coeff(r,s)
    check(chi!=0 and sp.expand(J-chi*r**s)==0,'actual profile identity')
    for k in [0,1]:
        scalar=sp.Rational(B*s,B*s-1-k)
        dF=sp.expand(scalar*v**k*(sp.diff(F,r)-v*sp.diff(F,v)/(B*r)))
        dG=sp.expand(scalar*v**k*(sp.diff(G,r)-v*sp.diff(G,v)/(B*r)))
        check(sp.expand(jac(dF,G)+jac(F,dG)-s*chi*r**(s-1)*v**k)==0,'direct source lift')
        for d,H in [(m,dF),(n,dG)]:
            for (i,h),coef in sp.Poly(H,r,v).terms():
                if coef:
                    check(0<=i<d and 0<=h<B*d and R*i-Q*h<P*d,'complete envelope')
                    check(P*d-R*i+Q*h==R+k*Q,'exact deficit')

labels=0
for B in range(3,17):
    s=B-2; C=B*(B-1)-1
    for a in range(1,B-1):
        c=B-1-a
        for e in [0,1]:
            for P in range(1,C+1):
                if (B*a-e)%P or (B*c-1+e)%P: continue
                K=(B*a-e)//P; L=(B*c-1+e)//P
                if min(K,L)<1: continue
                for Q in range(1,6):
                    m=K*Q+a; n=L*Q+c; R=B*Q+P
                    if math.gcd(P,Q)!=1 or m>=n or math.gcd(m,n)!=1: continue
                    labels+=1
                    for d,length in [(m,K),(n,L)]:
                        for j in range(1,length+1):
                            i=d-Q*j; h=B*d-R*j
                            for k in [0,1]:
                                check(i>=1 and h>=0,'positive central powers')
                                check(0<=i-1<d and 0<=h+k<B*d,'strict support after lift')
                                check(P*d-R*(i-1)+Q*(h+k)==R+k*Q,'label-uniform lift weight')
                    for k in range(s+1):
                        for ell in range(s-k+1):
                            check(C-B*(k+ell)-k>=1,'source denominator')
                    check(B*(m+n)-1==(K+L)*R,'uniform block-size identity')
for B in range(4,13):
    c=B-2
    for Q in range(1,8):
        R=B*Q+1
        for ell in range(1,6):
            i=c+ell*Q-1; h=ell*R
            check(R*c-R*i+Q*h==R,'note-03 row deficit')
print(f'PASS: {count} exact assertions; {labels} enumerated label calibrations; both rational profile roots')
