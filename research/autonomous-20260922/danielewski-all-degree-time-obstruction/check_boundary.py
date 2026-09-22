#!/usr/bin/env python3
"""Exact author checks for the boundary-line adapter, not a proof audit."""
from pathlib import Path
import hashlib
import sympy as s

x,v,w,a,u=s.symbols('x v w a u')
d=(2*v-a)/a**2
F=w**2-x*d
G=w**3-w-s.Rational(3,2)*x*w*d

def bracket(f,g):
    return s.expand(x**2*(s.diff(f,x)*s.diff(g,v)-s.diff(f,v)*s.diff(g,x))
        +(2*v-a)*(s.diff(f,x)*s.diff(g,w)-s.diff(f,w)*s.diff(g,x))
        +2*x*w*(s.diff(f,v)*s.diff(g,w)-s.diff(f,w)*s.diff(g,v)))

J=bracket(F,G)
for vi in (s.Integer(0),a):
    assert s.cancel(J.subs({x:0,v:vi})-1)==0
    assert s.cancel(F.subs({x:0,v:vi})-w**2)==0
    assert s.cancel(G.subs({x:0,v:vi})-(w**3-w))==0
assert s.cancel(J.subs({x:1,v:0,w:0})-1)==-s.Rational(3,2)/a
# The tested point is an actual point of x^2 w=v(v-a).
assert (x**2*w-v*(v-a)).subs({x:1,v:0,w:0})==0
assert s.gcd(2*w,3*w**2-1)==1  # immersion of the boundary curve
assert (w**2).subs(w,1)==(w**2).subs(w,-1)
assert (w**3-w).subs(w,1)==(w**3-w).subs(w,-1)==0
# Verify both charts by direct polynomial Jacobians, independently of the
# intrinsic bracket expression above.
for vv,ww in [(x**2*u,x**2*u**2-a*u),
              (a+x**2*u,x**2*u**2+a*u)]:
    fj=F.subs({v:vv,w:ww}, simultaneous=True)
    gj=G.subs({v:vv,w:ww}, simultaneous=True)
    jj=s.diff(fj,x)*s.diff(gj,u)-s.diff(fj,u)*s.diff(gj,x)
    assert s.cancel(jj-J.subs({v:vv,w:ww}, simultaneous=True))==0
    assert s.cancel(jj.subs(x,0)-1)==0
# General algebra of the zero-degree restriction: in each boundary local
# chart, F_w=0 forces a product of polynomials to equal a nonzero constant.
A0,A1,B0,B1=s.symbols('A0 A1 B0 B1')
f=A0+x*(A1+w**2)
g=B0+B1*w
assert s.cancel((s.diff(f,x)*s.diff(g,w)-s.diff(f,w)*s.diff(g,x)).subs(x,0)-B1*(A1+w**2))==0
print('PASS: both actual charts, boundary immersion/collision, and hostile joint-boundary first jet')
print('The import of Gwozdziewicz Theorem 1.1 is a paper-proof dependency, not tested by this script.')
print('checker_sha256='+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
