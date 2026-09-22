#!/usr/bin/env python3
"""Exact scoped checks; the proof supplies fullness and saturation."""
import sympy as s
x,y,t,v,U,R=s.symbols('x y t v U R')
h=x**3*y-1
z=x**2*y*h
r=h+x
u=s.expand(z+2*h+1+x)
assert s.expand(x*z-h*(h+1)) == 0
assert s.expand(x*u-r*(r+1)) == 0
assert s.expand(x**2*y*x-h) == 1

def gradient_unit(f):
    return list(s.groebner([s.diff(f,y),s.diff(f,x)],y,x,domain=s.QQ)) == [1]
assert gradient_unit(u)
assert gradient_unit(x)
assert not gradient_unit(x*x+y*y)  # negative oracle
assert not gradient_unit(u-x)     # deliberately mutated submersion
chart={x:t,y:t**-3+v*t**-2}
assert s.expand(h.subs(chart)-v*t) == 0
assert s.expand(u.subs(chart)-(v+1+t*(v+1)**2)) == 0
X=t;Y=t**-3+v*t**-2
assert s.diff(X,t)*s.diff(Y,v)-s.diff(X,v)*s.diff(Y,t)==t**-2

def order(a):
    return min(k[0] for k,c in s.Poly(s.expand(a.subs(chart)*t**15),t).terms())-15
assert order(x)==order(h)==1
assert order(s.Integer(1))==0
assert order(y)==-3
assert order(h+1)==0  # mutated positive-order candidate
X=R*(R+1)/U
Y=U**2*(U-R)/(R**3*(R+1)**2)
assert s.factor(u.subs({x:X,y:Y})-U)==0
assert s.factor(r.subs({x:X,y:Y})-R)==0
jac=s.factor(s.diff(X,U)*s.diff(Y,R)-s.diff(X,R)*s.diff(Y,U))
assert jac == -U/(R**2*(R+1)**2)
assert [s.residue(jac,R,a) for a in [0,-1]] == [2*U,-2*U]
assert s.Poly(u,x,y).total_degree()==7
assert s.Poly(s.expand(x*r),x,y).total_degree()==5
print('PASS: exact identities, gradient oracle, boundary chart, controls, generic curve and residues')
