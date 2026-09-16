#!/usr/bin/env python3
"""Exact calibrations of the U1 quadratic-coordinate proof; no degree cutoff claim."""
from __future__ import annotations
import hashlib, json, platform
from pathlib import Path
import sympy as s
x,y,p,z,q,w,r,v=s.symbols('x y p z q w r v')
checks=[]
def require(name,e):
    if s.cancel(s.expand(e))!=0: raise AssertionError((name,s.factor(e)))
    checks.append(name)
def J(F,G): return s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x)

# Exact negative-weight injectivity for the possible degenerate quadratic faces.
for h in range(2,10):
    for i in range(7):
        for j in range(7):
            F=x**h*y*y; H=x**i*y**j; weight=2*i-h*j
            require(f'quadratic leading injectivity h={h},i={i},j={j}',
                    J(F,H)+weight*x**(h-1)*y*H)
for h in range(1,7):
    Z=x**h*y
    for i in range(6):
        for j in range(6):
            H=x**i*y**j; weight=i-h*j
            require(f'mixed leading injectivity h={h},i={i},j={j}',
                    J(3*Z**2+2*Z,H)+weight*x**(h-1)*(6*Z+2)*H)
# Discriminant and anti-invariant derivative, with symbolic coefficients.
A=x**3-2*x+2; B=x**4+x-1; C=x**5-x*x+3
P=A*y*y+B*y+C; Z=2*A*y+B
D=B*B-4*A*C; R=4*A*p+D
require('discriminant substitution',Z*Z-R.subs(p,P))
V=1/(x*x+1); U=p*p+1/p
# A rational mate trial; compare the native Jacobian with the generic-fibre ODE.
Q=U.subs(p,P)+V*Z
expected=-R*s.diff(V,x)-s.diff(R,x)*V/2
require('native versus generic odd ODE',J(P,Q)-expected.subs(p,P))
# The bad squarefree degree-one case: P=xy^2+y has only rational mates.
P=x*y*y+y; Z=2*x*y+1
Q=-Z/(2*P)
require('degree-one-discriminant rational mate',J(P,Q)-1)
# Both components at P=0 force opposite numerator values.
require('branch plus',Z.subs(y,0)-1)
require('branch minus',s.cancel(Z.subs(y,-1/x))+1)
# Actual success sector: constant leading A; classify all mates/inverses.
for a in (s.Rational(1),s.Rational(2,3),s.Rational(-2)):
    for alpha in (s.Rational(1),s.Rational(-3)):
        b=x+1; beta=s.Rational(5)
        c=(b*b-alpha*x-beta)/(4*a)
        P=a*y*y+b*y+c; Z=2*a*y+b
        Q=-2*Z/alpha+P
        require(f'good J a={a} alpha={alpha}',J(P,Q)-1)
        # Inverse: Z0=-(alpha/2)(V-U), x=(Z0^2-4aU-beta)/alpha.
        U,Vv=s.symbols('U V')
        Z0=-alpha*(Vv-U)/2
        X=(Z0*Z0-4*a*U-beta)/alpha
        Y=(Z0-b.subs(x,X))/(2*a)
        for name,lhs,rhs in [
            ('X(P,Q)',X.subs({U:P,Vv:Q},simultaneous=True),x),
            ('Y(P,Q)',Y.subs({U:P,Vv:Q},simultaneous=True),y),
            ('P(X,Y)',P.subs({x:X,y:Y},simultaneous=True),U),
            ('Q(X,Y)',Q.subs({x:X,y:Y},simultaneous=True),Vv)]:
            require(f'{name} a={a} alpha={alpha}',lhs-rhs)
# Poisson-to-quadratic chart conversion, arbitrary nonconstant a,b,c.
for n in (2,4,6):
    a=q*q+q+1; b=q**3-q; c=q*q+2
    F=a*r+b*w+c
    for e in (0,1):
        actual=F.subs({w:e+q**n*v,r:(2*e-1)*v+q**n*v*v},simultaneous=True)
        target=a*q**n*v*v+((2*e-1)*a+b*q**n)*v+e*b+c
        require(f'chart quadratic n={n} e={e}',actual-target)
print(json.dumps({'status':'PASS','assertions':len(checks),'python':platform.python_version(),
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'finite identities calibrate the unbounded proof, not exhaustive search',
 'checks':checks},indent=2))
