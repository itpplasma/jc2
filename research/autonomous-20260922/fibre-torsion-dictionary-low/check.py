#!/usr/bin/env python3
"""Exact Q differentiation and independently parameterized fibre controls."""
import sympy as s
x,y,c=s.symbols('x y c')
u=x+x*x*y
D=lambda f:s.expand(s.diff(u,x)*s.diff(f,y)-s.diff(u,y)*s.diff(f,x))
P,Q=1-2*x*y,4*y*y
E=lambda f:s.expand(P*s.diff(f,x)+Q*s.diff(f,y))
div=s.diff(P,x)+s.diff(Q,y)
T=lambda f:s.expand(E(f)+div*f)
def zero(f): assert s.cancel(f)==0, f
zero(E(u)-1); zero(div-6*y)
zero(D(x*y)-u); zero(D(y)-(1+2*x*y))
zero(T(x)+1-2*D(y)); zero(T(1)-6*y)
zero(D(1/x)-1)
# Independent parametrizations of actual fibres, not module recurrences.
zero(u.subs(y,(c-x)/x**2)-c)
zero(u.subs(x,0)); zero(u.subs(y,-1/x))
assert (x*y).subs(x,0)==0 and (x*y).subs(y,-1/x)==-1
zero((1+x*y)-y*x-1)
for n in range(1,9):
    f=y**n
    zero(T(f)-2*(2*n+3)*y**(n+1))
    primitive=x*y**(n+1)/s.Integer(2*n+1)+y**n/s.Integer(2*(2*n+1))
    lhs=u*y**n+s.Rational(n,2*(2*n+1))*y**(n-1)
    zero(lhs-D(primitive))
    assert s.expand(u*y**n-s.Rational(n,2*(2*n+1))*y**(n-1)-D(primitive))!=0
for f in [x,y,x*y,x**2+y**3]:
    zero(T(D(f))-D(E(f)))
    assert s.expand(E(D(f))-D(E(f)))!=0
    h=x+y
    shifted=E(f)+h*D(f)+(div+D(h))*f
    zero(shifted-T(f)-D(h*f))
# Pullback alpha: x alpha=-dx/x, coefficient independent of c.
zero(s.diff(-1/x,c))
print('PASS: exact source/fibre certificates, connection correction and lift invariance; recurrence n=1..8; sign mutations rejected.')
