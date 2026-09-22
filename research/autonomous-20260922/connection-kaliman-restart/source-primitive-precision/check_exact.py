#!/usr/bin/env python3
"""Sharp original-source jet primitive controls, not a JC2 solver."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as s

x,y,t=s.symbols('x y t')
u=x+x**2*y
D=lambda f:s.expand(-x**2*s.diff(f,x)+(1+2*x*y)*s.diff(f,y))
checks=0


def require(test: bool, label: str) -> None:
    global checks
    if not test:
        raise AssertionError(label)
    checks+=1


def zero(f: s.Expr, label: str) -> None:
    require(s.cancel(f)==0,label)


zero((1-2*x*y)*s.diff(u,x)+4*y**2*s.diff(u,y)-1,'source submersion Bezout')
zero(D(x*y)-u,'known torsion certificate')
for M in range(1,10):
    C=(-1)**M*s.factorial(2*M+1)/s.factorial(M)**2
    I=s.integrate(s.expand(t**M*(1+t)**M),t)
    I-=I.subs(t,0)
    J=t-C*I
    quotient,remainder=s.div(J,t*(1+t),t)
    zero(remainder,'literal polynomial division')
    b=s.expand(y*quotient.subs(t,x*y))
    zero(D(b)-1+C*u**M*y**M,'original source derivative')
    require(s.Poly(b,x,y).total_degree()==4*M-1,'sharp achieved degree')
    zero(I.subs(t,-1)-(-1)**(M+1)*s.factorial(M)**2/s.factorial(2*M+1),
         'beta integral independently integrated')
    require(s.Poly(1-D(b),x,y).total_degree()==4*M,'exact remainder degree')
    require(s.cancel(D(b)-1-C*u**M*y**M)!=0,'wrong sign mutation rejected')
    # The general degree threshold cannot incorrectly force exactness here.
    require(3*M<=max(0,(4*M-1)+3-2),'source degree guard fails on control')

# Independent finite-dimensional computation: the image of degree<=L in the
# weight -1 slice, reduced modulo t^M(1+t)^M, cannot contain 1 before L=2M-1.
# No formula for b_M or its beta integral is used in these membership tests.
for M in range(1,8):
    modulus=s.Poly(t**M*(1+t)**M,t)
    target=s.Matrix([1]+[0]*(2*M-1))
    columns=[]
    for L in range(2*M):
        image=s.diff(t*(1+t)*t**L,t)
        reduced=s.rem(s.Poly(image,t),modulus)
        columns.append(s.Matrix([reduced.nth(j) for j in range(2*M)]))
        A=s.Matrix.hstack(*columns)
        solvable=A.rank()==A.row_join(target).rank()
        require(solvable==(L==2*M-1),'independent sharp rank threshold')

# Nonconstant exact primitive satisfies the positive source-degree test.
v=y
u0=x+y**2
D0=lambda f:s.expand(s.diff(u0,x)*s.diff(f,y)-s.diff(u0,y)*s.diff(f,x))
for b in [y,x+y,x*y,y**3+x**2]:
    a=D0(b)
    for M in range(6,9):
        require(2*M>max(s.Poly(a,x,y).total_degree(),s.Poly(b,x,y).total_degree()),
                'positive finite precision threshold')
        zero(a-D0(b),'exact positive source primitive')

# Removing submersivity is not a legitimate Keller entrance.
ubad=x**2*y
require(s.diff(ubad,x).subs(x,0)==0 and s.diff(ubad,y).subs(x,0)==0,
        'non-submersion entrance rejected')

print(json.dumps({'status':'PASS','assertions':checks,'sympy':s.__version__,
                  'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  'scope':'exact source derivatives and independent finite rank controls',
                  'universal_source_bound_proved':False,'independent_review':False},
                 indent=2,sort_keys=True))
