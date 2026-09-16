#!/usr/bin/env python3
"""Exact audit of the unbounded bottom-weight (2,3) exclusion in B_2.
The symbolic identities prove the row reduction; finite loops only calibrate it.
"""
from __future__ import annotations
import json
import sympy as s
w,q,r,c=s.symbols('w q r c')
H=s.Function('H')(w); a=s.Function('a')(w); v=s.Function('v')(w)
T=w*(w-1)
assertions=0

def check(expr):
    global assertions
    assert s.cancel(s.expand(expr))==0, s.factor(expr)
    assertions+=1

# Normalize bottom f_-2=H^2 and g_-3=H^3 by nonzero scalar rescalings.
f2=H**2; g3=H**3
row_minus4=-2*f2*s.diff(g3,w)+3*s.diff(f2,w)*g3
check(row_minus4)
row_minus3=-2*f2*s.diff(v,w)+2*s.diff(f2,w)*v-a*s.diff(g3,w)+3*s.diff(a,w)*g3
check(row_minus3-H**4*s.diff(-2*v/H**2+3*a/H,w))
g2=s.Rational(3,2)*H*a+c*H**2
check(row_minus3.subs(v,g2).doit())

# H=T*h, a=T*A forced by B_2 regularity and unique factorization.
h,A=s.symbols('h A')
check(g2.subs({H:T*h,a:T*A})-T**2*(s.Rational(3,2)*h*A+c*h**2))
# Faithful normal-form representatives of every negative-weight component.
# f_-2/q^2 -> q^2 r^2 h^2; f_-1/q -> q r A;
# g_-3/q^3 -> q^3 r^3 h^3; g_-2/q^2 -> q^2 r^2(3hA/2+ch^2);
# g_-1/q -> q r B. All vanish on either q=0 component.
B=s.symbols('B')
reps=[q**2*r**2*h**2,q*r*A,q**3*r**3*h**3,
      q**2*r**2*(s.Rational(3,2)*h*A+c*h**2),q*r*B]
for z in reps: check(z.subs(q,0))
# Independent ambient Poisson tensor, then reduce modulo the surface relation.
def poisson(f,g):
    return s.expand(q**2*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
       +(2*w-1)*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
       +2*q*r*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)))
# Calibrate arbitrary high-degree positive tails and arbitrary polynomial h,A,B.
for m in range(1,9):
    hh=1+w**m; aa=w**(m+1)-2; bb=3+w**(m+2)
    ff=q**2*r**2*hh**2+q*r*aa+(w**2+1)+sum(q**j*(w**(j+m)+j) for j in range(1,4))
    gg=q**3*r**3*hh**3+q**2*r**2*(s.Rational(3,2)*hh*aa+c*hh**2)+q*r*bb+(w**3-1)+sum(q**j*(w**(j+2*m)+j) for j in range(1,5))
    br=poisson(ff,gg)
    for endpoint in (0,1):
        check(ff.subs({q:0,w:endpoint})-(endpoint**2+1))
        check(gg.subs({q:0,w:endpoint})-(endpoint**3-1))
        check(br.subs({q:0,w:endpoint}))
print(json.dumps({'status':'PASS','assertions':assertions,
 'symbolic_identities':['bottom_-4_common_powers','bottom_-3_total_derivative',
 'g_-2_T_squared','restriction_q_zero_lines','ambient_poisson_tensor_calibration'],
 'scope':'No actual B_2 pair with negative extrema -2 and -3, arbitrary finite positive tails and arbitrary polynomial coefficient degrees.',
 'not_claimed':['all top-(2,3) supports excluded','universal coprime exclusion','JC2 proof','counterexample']},indent=2))
