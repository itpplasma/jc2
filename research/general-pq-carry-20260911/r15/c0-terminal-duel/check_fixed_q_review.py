#!/usr/bin/env python3
"""Independent exact calibrations; unbounded proof is in the review note."""
import hashlib, json, platform
from pathlib import Path
import sympy as s
q,w,r,t=s.symbols('q w r t')
checks=[]
def check(name, expr):
    if s.expand(expr)!=0: raise AssertionError((name,expr))
    checks.append(name)
for n in [1,2,4,6]:
    H=w*w-w-q**n*r
    gb=s.groebner([H],w,r,q,domain=s.QQ)
    def red(e): return gb.reduce(s.expand(e))[1]
    def bq(g): return red(q**n*s.diff(g,w)+(2*w-1)*s.diff(g,r))
    for m in range(13):
        for a in range(4):
            B=q**a*r**m
            A=-B/2
            want=(s.diff(B,r)+(4*r*s.diff(B,r)+2*B)*q**n)/2
            check(f'recurrence/n={n}/m={m}/a={a}',bq(A+w*B)-want)
    # Include the nonzero RHS separately at m=0.
    check(f'constant-case/n={n}',bq((w-s.Rational(1,2))*r**0)-q**n)
    # Sum-of-brackets is an identity, not a single bracket-one pair.
    if n>1:
        left=bq(r*(2*w-1))
        wrq=red(-q**n*s.diff(r*q,q)+n*r*q**(n-1)*s.diff(r*q,r))
        check(f'sum-brackets/n={n}',left-s.Rational(6,n-1)*wrq-1)
    # The localized mate is exact but prohibited as a polynomial witness.
    check(f'localized-mate/n={n}',q**n*s.diff(w/q**n,w)-1)
# Separate plane differentiation, not the quotient bracket implementation.
x,y=s.symbols('x y')
for n in [2,4,6]:
    p=x+x**(n+1)*y
    Q=x**(-n)
    check(f'native-rational-J/n={n}',s.diff(p/n,x)*s.diff(Q,y)-s.diff(p/n,y)*s.diff(Q,x)-1)
    check(f'native-rational-collision/n={n}',p.subs({x:1,y:0})-p.subs({x:-1,y:-2}))
    if s.denom(s.cancel(Q))==1: raise AssertionError('localization not rejected')
    checks.append(f'native-localization-rejected/n={n}')
print(json.dumps({'status':'PASS','scope':'exact finite calibrations, not a universal inference','checks':len(checks),'python':platform.python_version(),'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'names':checks},indent=2))
