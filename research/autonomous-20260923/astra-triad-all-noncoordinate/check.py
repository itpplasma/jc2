#!/usr/bin/env python3
"""Exact behavioral checks for the degree-nine no-line submersion control."""
import sympy as s

x, y, V, U, r = s.symbols("x y V U r")
z = x*y
d = 1-x*x+x**3*y
h = x*(z-1)**2+y
v = s.expand(x*h)
u = s.expand(d*h)


def zero(expr):
    assert s.cancel(expr) == 0


zero(s.diff(v,x)*s.diff(u,y)-s.diff(v,y)*s.diff(u,x)-u)
zero(x*h-(z-1)*d-1)
print("PASS polynomial Jacobian and disjoint-factor certificate")

K = U**2-V**2*(V-1)
xinv = V*U/K
yinv = K*(U**2-V*(V-1)**2)/U**3
zero(xinv.subs({V:v,U:u}, simultaneous=True)-x)
zero(yinv.subs({V:v,U:u}, simultaneous=True)-y)
zero(v.subs({x:xinv,y:yinv}, simultaneous=True)-V)
zero(u.subs({x:xinv,y:yinv}, simultaneous=True)-U)
zero(K.subs({V:v,U:u}, simultaneous=True)-d*h*h)
print("PASS full rational inverse in both directions and fibre denominator")

zero(d.subs(y,(x*x-1)/x**3))
xh = r/(1+r*r)
yh = -r*(1+r*r)
zero(h.subs({x:xh,y:yh}, simultaneous=True))
zero(d.subs({x:xh,y:yh}, simultaneous=True)-1/(1+r*r))
zero((x/d).subs({x:xh,y:yh}, simultaneous=True)-r)
# Verify the reverse composition intrinsically modulo the defining equation h.
for expr in (xh.subs(r,x/d)-x, yh.subs(r,x/d)-y):
    numerator = s.Poly(s.cancel(expr).as_numer_denom()[0],y,x)
    assert s.rem(numerator,s.Poly(h,y,x)).is_zero
print("PASS both zero-fibre parametrizations, including reverse composition")

gradient = s.groebner([s.diff(u,x),s.diff(u,y)],y,x)
assert list(gradient) == [1]
print("PASS independent gradient ideal Groebner basis = [1]")

# Negative control: a multiplicity-two zero fibre cannot be a submersion.
mutated = s.groebner([s.diff(u*u,x),s.diff(u*u,y)],y,x)
assert list(mutated) != [1]
zero(s.diff(u*u,x).subs({x:0,y:0}))
zero(s.diff(u*u,y).subs({x:0,y:0}))
print("PASS mutated u^2 is rejected by the gradient oracle")

disc = s.factor(s.discriminant(K,V))
assert disc == -U**2*(27*U**2+4)
zero(K.subs(U**2,-s.Rational(4,27))+(V-s.Rational(2,3))**2*(V+s.Rational(1,3)))
print("PASS complete nonzero-fibre discriminant and exceptional factorization")
print("NO CLAIM: the exact nonsingular triad is excluded or realized")
