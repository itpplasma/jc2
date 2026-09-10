#!/usr/bin/env python3
"""Exact checks for the derivative-resultant handle; no JC2 claim."""
from __future__ import annotations
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sympy as s

counts: Counter[str] = Counter()

def eq(a, b, label):
    if s.cancel(a-b) != 0:
        raise AssertionError((label, a, b))
    counts[label] += 1

def require(condition, label):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1

def res(f, g, t):
    ff, gg = s.Poly(f,t), s.Poly(g,t)
    d = ff.degree()
    cols = [s.Poly(s.rem(t**j*g,f,t),t) for j in range(d)]
    M = s.Matrix(d,d,lambda i,j:cols[j].nth(i))
    return s.factor(ff.LC()**gg.degree()*M.det())

t,u,v,l,z=s.symbols('t u v l z')
for n,m in [(3,4),(4,6),(4,7)]:
    f=n*t**(n-1)+u
    g=m*t**(m-1)+v
    R=res(f,g,t)
    require(R != 0,'nonzero_weight_control')
    eq(R.subs({u:l**(n-1)*u,v:l**(m-1)*v},simultaneous=True),
       l**((n-1)*(m-1))*R,'derivative_resultant_weight')

for H,a,b in [(t+1,2,3),(t+1,3,4),(t*t+1,2,3)]:
    A=H**a
    B=H**b
    f=s.diff(A,t)
    g=s.diff(B,t)
    n=s.degree(A,t)
    eq(g,s.Rational(b,a)*H**(b-a)*f,'derivative_divisibility')
    eq(s.degree(s.gcd(f,g),t),n-1,'initial_derivative_gcd')
    R=res(f+z,g+5*z,t)
    require(R != 0,'nonzero_deformation_control')
    order=min(k[0] for k,c in s.Poly(R,z).terms())
    require(order>=n-1,'Sylvester_corank_drop')

# Finite rational instances corroborate the paper inequality, not an all-degree scan.
for alpha,beta,p,q in [(1,2,2,3),(1,3,6,9),(2,3,6,9),(3,5,8,12),(1,4,9,15)]:
    L=beta-alpha
    n,m=beta*p,beta*q
    D,h=(n-1)*(m-1),n-1
    for epsilon in [-Fraction(L),-Fraction(1,n)]:
        for delta in [Fraction(1,n),Fraction(alpha)]:
            e0,einf=epsilon.denominator,delta.denominator
            lower=((L+epsilon)*D+Fraction(h,e0))/beta
            upper=((L+delta)*D-Fraction(h,einf))/beta
            N=lower.numerator//lower.denominator+1
            require(upper-lower>=3,'interval_width')
            require(0<N<D and lower<N<upper,'integer_feasibility')

root=Path(__file__).resolve().parent
print(json.dumps({
    'status':'PASS','sympy':s.__version__,'assertions':sum(counts.values()),
    'groups':dict(sorted(counts.items())),
    'sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest()
              for n in ['resultant-handle-audit.md','check_handle.py']},
    'scope':'Finite exact checks. General feasibility and rank-defect arguments are author proofs, not independent review or a JC2 proof.'
},indent=2,sort_keys=True))
