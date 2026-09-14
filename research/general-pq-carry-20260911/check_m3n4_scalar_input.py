#!/usr/bin/env python3
"""Reconstruct the upstream nonzero W(0) consequence from finite coefficients.

Uses the finite binomial engine included in this research checkpoint, not any
m=3 solver or saved equations. No files or network are read or written.
"""
import sympy as S
from check_finite_moment_coordinates import unit_power,convolution
r,w,z=S.symbols('r w z')
a0,a1,a2,W,Y,U,Z,X,V,lam=S.symbols('a0 a1 a2 W Y U Z X V lam')
A=-r*w**3+a2*w*w+a1*w+a0
B=r*W*w*w+(r*Y-a2*W)*w+U
C=r*Z*w*w+(r*X-a2*Z)*w+V
Q=-r*W*Z*w-W*(r*X-a2*Z)-Z*(r*Y-a2*W)-a2*W*Z
RR=r*W**3
P4=A**4+S.Rational(4,3)*A*A*B+S.Rational(4,3)*A*C+S.Rational(2,9)*B*B+S.Rational(4,9)*Q-S.Rational(4,81)*RR
P2=A*A+S.Rational(2,3)*B
unit=[S.S.One,-a2/r,-a1/r,-a0/r]
Bp=S.Poly(B,w);Cp=S.Poly(C,w)

def coeff_term(e,i,j,k):
 bc=S.Poly(S.expand(B**i*C**j),w)
 nmax=3*e+bc.degree()-k
 if nmax<0:return S.S.Zero
 cc=unit_power(unit,S.Integer(e),nmax)
 return (-r)**e*sum(bc.nth(l)*cc[3*e+l-k] for l in range(bc.degree()+1) if 0<=3*e+l-k<=nmax)

def N(k):
 val=S.S.Zero
 for n,scale in [(4,1),(2,lam)]:
  for i in range(8):
   for j in range(5):
    if 3*(n+2)-4*i-7*j < k:continue
    val+=scale*S.binomial(S.Rational(n,3),i+j)*S.binomial(i+j,i)*coeff_term(n+2-2*i-3*j,i,j,k)
 val-=S.Poly(S.expand(A*A*(P4+lam*P2)),w).nth(k) if k>=0 else 0
 return S.cancel(S.expand(val))
ns={k:N(k) for k in (5,2,-1)}
a,h=S.symbols('a h')
E=18*U*Z+18*V*W+2*W**3+18*a*W*Z+27*lam*Z
first=S.expand(ns[5].subs({a2:a*r-1,a1:a,a0:h})).coeff(r,2)
assert S.cancel(first+2*E/81)==0,first
n4=S.cancel(ns[2].subs({a2:-1,a1:a,a0:h})).subs(r,0)
n7=S.cancel(ns[-1].subs({a2:-1,a1:a,a0:h})).subs(r,0)
check=81*(3*n7+n4*W)-W*(W*W*(4*U+2*a*W+3*lam)-18*Z*Z)-(2*U+4*a*W)*E
print('N4(0)=',S.factor(n4))
print('N7(0)=',S.factor(n7))
assert S.cancel(check)==0,S.factor(check)
print('PASS scalar W0 input, reconstructed from independent finite binomial extraction')
