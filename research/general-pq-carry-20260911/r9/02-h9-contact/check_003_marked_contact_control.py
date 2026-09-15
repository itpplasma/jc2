#!/usr/bin/env python3
"""Exact all-root regressions for 003-marked-contact-source-control.md.
Predictions frozen before this checker is run:
P1: modulo 54*b**2-36*b+5, 4*h'*k-3*h*k'=4*b*e != 0.
P2: k**3-h**4 has degree 16 and leading coefficient b*e/5.
P3: the displayed source P,Q satisfy both rectangles, starting faces,
    complete top-y faces and strict successor j-2*i bounds.
P4: their COMPLETE source Jacobian is -b*e*x*y**4, not constant.
P5: under x=1+t**16+z*t**11,y=t**(-4), their top rows are
    t**3*h(z),t**4*k(z), but the full source has exactly three terms:
    4*b*e*(t**6+z*t+t**(-10)). The last two terms are not dropped.
P6: the inverse binomial map recovers this nonconstant source polynomial.
P7: the full source top-y face of Delta=Q**3-P**4 cancels.
This is a non-Keller control, not a counterexample or an exclusion theorem.
Both roots of the quadratic are kept through exact quotient arithmetic.
"""
from __future__ import annotations
import sympy as s

x,y,z,t,q,b=s.symbols('x y z t q b')
mod=54*b*b-36*b+5
c=s.Rational(4,3)
d=s.Rational(2,9)+s.Rational(4,3)*b
e=s.Rational(4,9)*b-s.Rational(4,81)
PASS=0

def reduce(expr):
    return s.Poly(s.expand(expr),b).rem(s.Poly(mod,b)).as_expr().expand()

def check(name: str, condition):
    global PASS
    if not bool(condition):
        raise AssertionError('FAIL '+name)
    PASS+=1
    print('PASS '+name)

def zero(expr):
    return reduce(expr)==0

def rows(expr,var):
    out={}
    for term in s.Add.make_args(s.expand(expr)):
        power=int(term.as_powers_dict().get(var,0))
        out[power]=out.get(power,0)+term/var**power
    return {p:reduce(a) for p,a in out.items() if reduce(a)!=0}

hh=z**9+z**5+b*z
kk=z**12+c*z**8+d*z**4+e
C=4*b*e
check('quadratic separable',s.discriminant(mod,b)!=0)
check('source nonzero at BOTH roots',s.gcd(s.Poly(mod,b),s.Poly(b*e,b)).degree()==0)
check('angular exact contact',zero(4*s.diff(hh,z)*kk-3*hh*s.diff(kk,z)-C))
BB=reduce(kk**3-hh**4)
check('angular defect degree',s.degree(BB,z)==16)
check('angular defect exact coefficient',zero(s.Poly(BB,z).LC()-b*e/5))
check('angular congruence',all(k[0]%4==0 for k,v in s.Poly(BB,z).terms()))

qq=x*y**4-1
P=x**3*qq**9+x**2*y*qq**5+b*x*y**2*qq
Q=x**4*qq**12+c*x**3*y*qq**8+d*x**2*y**2*qq**4+e*x*y**3
for name,poly,r in [('P',P,3),('Q',Q,4)]:
    pp=s.Poly(s.expand(poly),x,y)
    support=pp.terms()
    check(name+' full rectangle',all(0<=i<=4*r and 0<=j<=12*r for (i,j),v in support))
    check(name+' strict successor',all(j-2*i<=4*r and (j-2*i<4*r or (i,j)==(4*r,12*r)) for (i,j),v in support))
    face=sum(v*x**i*y**j for (i,j),v in support if 4*i-j==4*r)
    check(name+' exact starting common-power face',zero(face-(x*qq**3)**r))
    check(name+' no larger starting weight',all(4*i-j<=4*r for (i,j),v in support))
    top_y=sum(v*x**i for (i,j),v in support if j==12*r)
    check(name+' whole top-y face',zero(top_y-x**(4*r)))

# Independent source oracle: q=x*y**4-1 and det D(q,y)/D(x,y)=y**4.
# Differentiate in q,y BEFORE replacing q, not the contact Wronskian.
Pq=s.expand(P.subs(x,(q+1)/y**4))
Qq=s.expand(Q.subs(x,(q+1)/y**4))
JJq=reduce(y**4*(s.diff(Pq,q)*s.diff(Qq,y)-s.diff(Pq,y)*s.diff(Qq,q)))
check('complete Jacobian in independent q,y chart',zero(JJq+b*e*(q+1)))
JJ=reduce(JJq.subs(q,qq))
check('complete source Jacobian is not constant',zero(JJ+b*e*x*y**4) and s.degree(JJ,x)==1)
kap=-b*e
check('exact affine source residual',zero(JJ-kap-kap*qq))
check('source fails at x=0',zero(JJ.subs(x,0)))

XX=1+t**16+z*t**11; YY=t**(-4)
for name,poly,target,top in [('P',P,hh,3),('Q',Q,kk,4)]:
    transformed=s.expand(poly.subs({x:XX,y:YY},simultaneous=True))
    rr=rows(transformed,t)
    check(name+' maximal terminal radial degree',max(rr)==top)
    check(name+' full terminal contact polynomial',zero(rr[top]-target))
    back=s.expand(transformed.subs(z,(x-1-t**16)*t**(-11)))
    check(name+' exact inverse source image',zero(back-poly.subs(y,t**(-4))))

# Full direct chart Jacobian is obtained from the independent full source,
# not by declaring that the leading Wronskian is its entire Jacobian.
DD=s.diff(XX,z)*s.diff(YY,t)-s.diff(XX,t)*s.diff(YY,z)
check('chart determinant',zero(DD+4*t**6))
JJchart=reduce(DD*JJ.subs({x:XX,y:YY},simultaneous=True))
check('three and only three source terms',zero(JJchart-C*(t**6+z*t+t**(-10))))
check('exact source row exponents',set(rows(JJchart,t))=={6,1,-10})
check('nonzero positive missing source row',zero(rows(JJchart,t)[1]-C*z))
check('nonzero negative missing source row',zero(rows(JJchart,t)[-10]-C))
check('inverse source residual',zero(s.expand((JJchart/DD).subs(z,(x-1-t**16)*t**(-11)))-JJ.subs(y,t**(-4))))

topP=s.Poly(s.expand(P),y).LC(); topQ=s.Poly(s.expand(Q),y).LC()
check('whole source defect top face cancelled',zero(topQ**3-topP**4))
simple=x*y*(x*qq**3)**5*qq
sr=rows(s.expand(simple.subs({x:XX,y:YY},simultaneous=True)),t)
check('supported defect has required radial row',max(sr)==12)
check('supported defect has required leading angular monomial',s.Poly(sr[12],z)==s.Poly(z**16,z))
print(f'{PASS} PASS; 0 FAIL')
