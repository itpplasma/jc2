#!/usr/bin/env python3
"""Locate the exact t-layer where the section-5 control's full-J Laurent
equation departs from J=const, using the ACTUAL P,Q (not an ansatz)."""
import sympy as sp

x, y, t, B = sp.symbols('x y t B')

Bxy = x**3*y**2
Wxy = x**2*y
G = x*(1-Bxy)
H = Wxy**3*(Bxy-1)**2
S = G+H
P = S**2 - y
Q = S**3 + S - sp.Rational(3,2)*x*y

J = sp.diff(P,x)*sp.diff(Q,y) - sp.diff(P,y)*sp.diff(Q,x)
J = sp.expand(J)
print("J(x,0) =", sp.expand(J.subs(y,0)))
print("J(0,y) =", sp.expand(J.subs(x,0)))

# substitute original chart x=B/t^2, y=t^3/B and expand kappa*J - 1 in Laurent series in t
Jsub = sp.cancel(J.subs({x: B/t**2, y: t**3/B}, simultaneous=True))
Jsub = sp.together(Jsub)
print("J in (t,B) chart (together):")
num, den = sp.fraction(Jsub)
num = sp.expand(num)
den = sp.expand(sp.cancel(den))
print("den =", den)

# Series expand in t around t=0, treat B as parameter; find lowest and next orders
ser = sp.series(Jsub, t, 0, 6).removeO()
ser = sp.expand(ser)
poly_t = sp.Poly(ser, t)
for (deg,), c in poly_t.terms():
    print(f"t^{deg} coeff: {sp.factor(c)}")
