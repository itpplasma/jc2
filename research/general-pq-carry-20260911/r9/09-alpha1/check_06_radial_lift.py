#!/usr/bin/env python3
"""Predictions frozen before execution.
P1: the explicit Z solves (E+C)Z=C*(1+(sigma*v+tau)/r)**s.
P2: direct Jacobians of both actual rational profiles, after the proposed
    fractional substitution, agree with the full source to every tested order.
P3: ord_r Z=-s for nonzero shifts and gcd(N,s)=1 for every label divisor.
No regression is used as a universal completion certificate.
"""
import math
import sympy as sp
r,v,eps,sigma,tau,z=sp.symbols('r v eps sigma tau z')
count=0

def check(ok,msg):
    global count
    if not bool(ok): raise AssertionError(msg)
    count+=1

def make_z(B):
    s=B-2; C=B*(B-1)-1
    return sp.expand(sum(sp.Rational(math.factorial(s)*C,
        math.factorial(k)*math.factorial(l)*math.factorial(s-k-l)*(C-B*(k+l)-k))
        *sigma**k*tau**l*v**k/r**(k+l)
        for k in range(s+1) for l in range(s-k+1)))

for B in range(3,13):
    s=B-2; C=B*(B-1)-1; Z=make_z(B)
    out=sp.expand(B*r*sp.diff(Z,r)-v*sp.diff(Z,v)+C*Z
                  -C*(1+(sigma*v+tau)/r)**s)
    check(out==0,'Euler source equation')
    num=sp.Poly(sp.expand(r**s*Z),r)
    c0=num.nth(0)
    check(sp.expand(c0).coeff(v,s)==C*sigma**s,'nonzero sigma pole coefficient')
    check(sp.expand(c0).subs(v,0)==sp.Rational(C,C-B*s)*tau**s,'nonzero tau pole coefficient')
    for ss,tt in [(1,0),(0,1),(1,1),(2,-3)]:
        check(sp.expand(c0.subs({sigma:ss,tau:tt}))!=0,'all sample shift strata retain pole')

B=3; Q=2; R=7; m=5; n=7; N=5; order=4
Z=make_z(B)

def truncate(p):
    p=sp.Poly(sp.expand(p),eps)
    return sp.Add(*(coef*eps**j for (j,),coef in p.terms() if j<=order))

def jac(f,g):
    return sp.expand(sp.diff(f,r)*sp.diff(g,v)-sp.diff(f,v)*sp.diff(g,r))

for xx in [sp.Rational(1,5),sp.Rational(2,5)]:
    A=1+z+xx*z*z
    gp=sp.expand(sum(sp.binomial(sp.Rational(n,m),j)*(A-1)**j for j in range(4)))
    fc=[1,1,xx]; gc=[gp.coeff(z,j) for j in range(4)]
    F0=sum(fc[j]*r**(m-Q*j)*v**(B*m-R*j) for j in range(3))
    G0=sum(gc[j]*r**(n-Q*j)*v**(B*n-R*j) for j in range(4))
    chi=sp.expand(jac(F0,G0)).coeff(r,1)
    check(chi!=0 and sp.expand(jac(F0,G0)-chi*r)==0,'independent face')
    for ss,tt in [(1,0),(0,1),(1,1)]:
        zz=sp.expand(Z.subs({sigma:ss*eps,tau:tt*eps})-1)
        def lift(coeffs,d):
            total=0
            for j,a in enumerate(coeffs):
                root=truncate(sum(sp.binomial(sp.Rational(j,N),h)*zz**h for h in range(order+1)))
                total+=a*r**(d-Q*j)*v**(B*d-R*j)*root
            return sp.expand(total)
        F=lift(fc,m); G=lift(gc,n)
        check(truncate(jac(F,G)-chi*(r+eps*(ss*v+tt)))==0,'direct all-tested-order Jacobian')
        Dt=lambda H: sp.diff(H,r)-v*sp.diff(H,v)/(B*r)
        expected=sp.Rational(3,2)*tt*Dt(F0)+3*ss*v*Dt(F0)
        check(sp.expand(F.coeff(eps,1)-expected)==0,'first-lift consistency')
for B in range(3,301):
    s=B-2; C=B*(B-1)-1
    check(math.gcd(C,s)==1,'valuation coprimality')
    for P in sp.divisors(C):
        check(math.gcd(C//P,s)==1,'all label-divisor ramification indices')
print(f'PASS: {count} exact assertions; direct order-{order} mixed-source Laurent Jacobians at both rational roots')
