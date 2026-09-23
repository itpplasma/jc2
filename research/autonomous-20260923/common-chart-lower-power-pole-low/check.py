#!/usr/bin/env python3
"""Exact independent checks of source centre and non-Keller support controls.
These computations are not the proof of GGV propagation or universal exclusion.
"""
import sympy as s
from fractions import Fraction
from math import gcd
z,lam,L=s.symbols('z lam L');b0,b1,b2,b3,b4=s.symbols('b0:5')
f=1/z;X=f+lam;Y=z**3*L-sum(b*z**(5-j) for j,b in enumerate([b0,b1,b2,b3,b4]))
c1=-b4;c2=-b3-lam*b4
Z=Y-c1/X-c2/X**2
assert s.limit(X**3*Z,z,0)==L-b2-2*lam*b3-lam**2*b4
# A sign mutation fails the valuation cancellation.
assert s.limit(z**-1*(Y+c1/X-c2/X**2),z,0)==-2*b4
for d in (8,22,24,26,100):
 T=(3*d,d); W=(3*d-4,d-1); V=(3*d-1,d-1)
 eta=lambda p:-p[0]+4*p[1];omega=lambda p:p[0]-3*p[1]
 assert eta(T)==eta(W)==d and omega(T)==0 and omega(W)==-1
 assert eta(V)==d-3 and omega(V)==2
 # Parent's control: V may dominate at (1,-2). No such uniqueness is used.
 assert V[0]-2*V[1]>T[0]-2*T[1]
 # Crossing T to V inside eta->omega occurs at t=3/5 and positive value.
 w=lambda p,t:(1-t)*eta(p)+t*omega(p)
 assert w(T,Fraction(3,5))==w(V,Fraction(3,5))>0
 assert w(W,Fraction(3,5))<w(T,Fraction(3,5))
 # Last edge fails required high-power lattice exactly as it must.
 q=(d//2)//gcd(d//2,3);M=2*q
 if q>1: assert not all(c%M==0 for c in V)
for a in range(1,61):
 for b in range(3*a+1,3*a+101):
  if gcd(a,b)!=1:continue
  t=Fraction(b-a,b-3*a)
  assert (t.denominator==1)==(b-3*a in (1,2))
print('PASS: exact E1 centre/residue, rejected sign mutation, start/end support controls including nonunique r=2, and primitive-normal arithmetic. No computation claims a Keller mate.')
