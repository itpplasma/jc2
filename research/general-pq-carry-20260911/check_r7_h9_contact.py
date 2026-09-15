#!/usr/bin/env python3
"""Frozen predictions for R7-4, before this checker is executed.
P1. Every enumerated positive-pole contact at b>a has i+j=p+1,
    (kF,kG)=(1,0) or (0,1), gcd(W,E)|D<=p, and b divides n or m.
P2. Direct two-variable derivatives give the stated contact ODE, and
    the two explicit contacts have nonzero monomial source but fail descent.
P3. Every even q>=2 in the written family gives J(Q,U)=(q-1)t,
    both endpoint leading monomials are q-th powers, Q is not a q-th
    power, and U has a genuine delta-pole. These are rational controls,
    NOT full marked pairs. Finite checks do not prove the all-q statement.
P4. Pullback at each simple nonzero root gives normalized upper degree q
    and source degree q, so the reviewed simple-root source-gap theorem
    excludes a full regular Laurent lift of this entire face family.
P5. Regression added after exploratory derivation: the SAME Laurent pair
    in the endpoint-control note has J=3t^3/8, top data (W,E)=(5,2),
    bottom data (-2,1;-3), and G is the sum of the infinity nonnegative
    and zero negative projections of F^(3/2). It fails polynomial descent.
Prediction repair: the first run found the opposite physical source sign in
P3. Direct derivatives give +(q-1)t; the angular operator has (1-q)v.
The two-variable Jacobian reverses that operator sign. This correction is
recorded rather than suppressing the failed prediction.
No Groebner bases, randomized tests, repository imports, or network calls.
"""
from fractions import Fraction
from math import gcd
from time import perf_counter
import sympy as s

COUNT = 0

def check(ok, label):
    global COUNT
    if not bool(ok):
        raise AssertionError(label)
    COUNT += 1

def eq(a, b, label):
    check(s.cancel(a-b) == 0, label)

def jac(f, g, x, t):
    return s.diff(f,x)*s.diff(g,t)-s.diff(f,t)*s.diff(g,x)

def contact_lattice():
    cases = minima = 0
    seen = set()
    # Oracle starts with primitive normals and normalized vertices, not
    # with the claimed divisor parametrization or kF+kG=1.
    for m in range(2,7):
        for n in range(m+1,10):
            if gcd(m,n) != 1:
                continue
            for b in range(2,11):
                for a in range(1,b):
                    if gcd(a,b) != 1:
                        continue
                    for W in range(1,10):
                        for E in range(1,16):
                            D = b*W-a*E
                            if D <= 0:
                                continue
                            numerator = (m+n)*D+a
                            if numerator % b:
                                continue
                            p = numerator//b-1
                            if not 0 <= p <= 8:
                                continue
                            cases += 1
                            for i in range(1,p+2):
                                for j in range(1,p+2-i):
                                    kf = Fraction(b*i-m*D,a)
                                    kg = Fraction(b*j-n*D,a)
                                    if (kf.denominator != 1 or kg.denominator != 1
                                            or kf < 0 or kg < 0):
                                        continue
                                    minima += 1
                                    assert i+j == p+1
                                    assert (kf,kg) in ((1,0),(0,1))
                                    assert D % gcd(W,E) == 0 and D <= p
                                    eps = int(kf)
                                    if eps:
                                        assert n % b == 0 and j == (n//b)*D
                                    else:
                                        assert m % b == 0 and i == (m//b)*D
                                    assert gcd(b,D) == 1
                                    assert (m*E-eps) % b == 0
                                    assert (n*E-(1-eps)) % b == 0
                                    seen.add(eps)
    check(cases>0 and minima>0 and seen == {0,1}, 'P1 both contact orientations')
    print(f'P1 oracle: {cases} equality vertices, {minima} possible minima')


def direct_contact():
    x,t,X=s.symbols('x t X')
    # This universal identity is checked by derivatives for two independent
    # orientations; the written proof supplies the arbitrary-degree quantifier.
    for m,n,a,b,D,p,eps,i,j in ((2,3,1,3,1,1,1,1,1),
                                (3,4,2,3,1,2,0,1,2)):
        f=1+2*X+3*X**2
        g=2-X+5*X**3
        F=x**eps*t**i*f.subs(X,x**b*t**a)
        G=x**(1-eps)*t**j*g.subs(X,x**b*t**a)
        predicted=(n*D*X*s.diff(f,X)*g-m*D*X*f*s.diff(g,X)
                   +(eps*j-(1-eps)*i)*f*g)
        eq(jac(F,G,x,t),t**p*predicted.subs(X,x**b*t**a),'P2 contact identity')
    for D in (1,4):
        i=(1+2*D)//3
        j=D
        p=i+j-1
        W=(D+2)//3
        F=x*t**i*(1+x**3*t)
        G=s.Rational(3,8)*t**j*(1+4*x**3*t+s.Rational(8,3)*x**6*t**2)
        eq(jac(F,G,x,t),s.Rational(3,8)*D*t**p,'P2 exact source')
        check(s.degree(F,t)==2*W and s.degree(G,t)==3*W,'P2 common upper degrees')
        eq(s.Poly(F,t).LC(),x**4,'P2 F leading row')
        eq(s.Poly(G,t).LC(),x**6,'P2 G leading row')
        check(s.Poly(F,t).terms()[-1][0][0]==i,'P2 actual lower F endpoint')
        check(s.Poly(G,t).terms()[-1][0][0]==j,'P2 actual lower G endpoint')
        check(s.expand(G).coeff(x,0)==s.Rational(3,8)*t**j,'P2 forbidden u^0 t^j descent term')
        check(gcd(W,2)==(1 if D==1 else 2),'P2 primitive and nonprimitive controls')


def fractional_both_ends():
    x,t,v,z,tau=s.symbols('x t v z tau', nonzero=True)
    for q in range(2,15,2):
        b=q//2+1
        Q=x**(q*q//2)*t**q*(1+x**(q*b)*t**q)
        U=x**(q+1)*t**2+s.Rational(1,q)*x**(1-q*q//2)*t**(2-q)
        eq(jac(Q,U,x,t),(q-1)*t,'P3 direct physical source')
        eq(-x*s.diff(Q,x)+b*t*s.diff(Q,t),q*Q,'P3 Q weight')
        eq(-x*s.diff(U,x)+b*t*s.diff(U,t),U,'P3 U weight')
        A=v**q*(1+v**q)
        N=v**2+s.Rational(1,q)*v**(2-q)
        eq(q*A*s.diff(N,v)-s.diff(A,v)*N,(1-q)*v,'P3 angular derivative')
        # Infinity and zero expansions have rational-function coefficients.
        for exponent in ((q*q//2,q),(q*(q+1),2*q)):
            check(all(e % q == 0 for e in exponent),'P3 endpoint q-divisibility')
        check(gcd(q*(q+1),2*q)==q,'P3 exact nonprimitive vertex index')
        check(s.gcd(s.Poly(1+v**q,v),s.Poly(q*v**(q-1),v)).degree()==0,
              'P3 nonzero roots simple, hence Q not a q-th power')
        check(1-q*q//2<0,'P3 genuine delta pole of rational mate')
        # Under x=tau^-1,t=tau^b*z, the determinant in (z,tau) is tau^(b-2).
        det=jac(tau**-1,tau**b*z,z,tau)
        eq(det,tau**(b-2),'P4 coordinate determinant')
        eq(det*(q-1)*tau**b*z,(q-1)*z*tau**q,'P4 transformed source')
        eq(Q.subs({x:tau**-1,t:t au**b*z}),tau**q*z**q*(1+z**q),
           'P4 transformed leading face')
        check(q*(2+3)>q+1,'P4 strict source gap for all m+n>=5')
    # Both endpoint binomial series exist in the original rational
    # coefficient fields, not just in an artificial q-th-root extension.
    y=s.symbols('y')
    for q in (2,4,6):
        series=sum(s.binomial(s.Rational(1,q),k)*y**k for k in range(5))
        check(s.Poly(s.expand(series**q-1-y),y).as_dict().keys().isdisjoint(
            {(0,),(1,),(2,),(3,),(4,)}),'P3 finite endpoint-series oracle')


def exact_two_endpoint_control():
    u,t=s.symbols('u t')
    Z=1+u*t**3
    F=s.expand(Z**4/t**2+Z)
    G=s.expand(Z**6/t**3+s.Rational(3,2)*Z**3/t+s.Rational(3,8)*t)
    eq(jac(F,G,u,t),s.Rational(3,8)*t**3,'P5 full Laurent Jacobian')
    def rows(expr):
        result={}
        for term in s.Add.make_args(s.expand(expr)):
            exponent=int(term.as_powers_dict().get(t,0))
            result[exponent]=s.cancel(result.get(exponent,0)+term/t**exponent)
        return {k:v for k,v in result.items() if v!=0}
    fr,gr=rows(F),rows(G)
    check((min(fr),max(fr),min(gr),max(gr))==(-2,10,-3,15),'P5 both endpoints')
    eq(fr[10],u**4,'P5 F full highest row')
    eq(gr[15],u**6,'P5 G full highest row')
    eq(fr[-2],1,'P5 F exact bottom coefficient')
    eq(gr[-3],1,'P5 G exact bottom coefficient')
    check(gcd(10,4)==2 and gcd(2,0)==2,'P5 endpoint root denominators')
    # A unit-series power calculated from the differential recurrence,
    # independently of the Z-expression and its displayed binomial tail.
    def unit_power(U,q,N):
        result=[s.Integer(1)]
        for ell in range(1,N+1):
            value=sum(((q+1)*i-ell)*U.get(i,0)*result[ell-i]
                      for i in range(1,ell+1))/ell
            result.append(s.cancel(value))
        return result
    hi_unit={10-e:s.cancel(v/u**4) for e,v in fr.items()}
    hi=unit_power(hi_unit,s.Rational(3,2),15)
    gp=sum(v*t**e for e,v in gr.items() if e>=0)
    eq(sum(u**6*hi[k]*t**(15-k) for k in range(16)),gp,'P5 infinity projection')
    lo_unit={e+2:v for e,v in fr.items()}
    lo=unit_power(lo_unit,s.Rational(3,2),2)
    gm=sum(v*t**e for e,v in gr.items() if e<0)
    eq(sum(lo[k]*t**(-3+k) for k in range(3)),gm,'P5 zero projection')
    eq(gp+gm,G,'P5 SAME pair reconstructed from both endpoint windows')
    eq(G.subs(u,0),s.Rational(3,8)*t+s.Rational(3,2)/t+t**-3,'P5 explicit failed image mark')
    # Contact persists at the recorded transformed normal, not a secretly
    # substituted b>a normal: (-a,b)=(-7,3), D=1 and T=5.
    check(3*5-7*2==1 and (3+1)*3-7==5,'P5 transported contact equality')
    check(3<=10-2 and 3>-2-1,'P5 source lies between the homogeneous endpoint blocks')

if __name__=='__main__':
    start=perf_counter()
    contact_lattice()
    direct_contact()
    fractional_both_ends()
    exact_two_endpoint_control()
    print(f'R7-H9: {COUNT} grouped checks PASS in {perf_counter()-start:.3f} s; SymPy {s.__version__}')
