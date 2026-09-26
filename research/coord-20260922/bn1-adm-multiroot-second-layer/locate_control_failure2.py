#!/usr/bin/env python3
import sympy as sp

x, y, t, B = sp.symbols('x y t B')

Bxy = x**3*y**2
Wxy = x**2*y
G = x*(1-Bxy)
H = Wxy**3*(Bxy-1)**2
S = G+H
P = S**2 - y
Q = S**3 + S - sp.Rational(3,2)*x*y

J = sp.expand(sp.diff(P,x)*sp.diff(Q,y) - sp.diff(P,y)*sp.diff(Q,x))
Jsub = sp.cancel(J.subs({x: B/t**2, y: t**3/B}, simultaneous=True))
num, den = sp.fraction(Jsub)
num = sp.expand(num)
den = sp.expand(den)
print("den =", den)
poly_num = sp.Poly(num, t, B)
# den = 2*B*t^7 (constant * B * t^7); extract as polynomial in t with B-poly coeffs
degs = sorted(set(m[0] for m in poly_num.monoms()))
print("t-degrees present in numerator:", degs[:15], "..." if len(degs)>15 else "")
for d in degs:
    if d > 20: break
    c = poly_num.coeff_monomial(t**d) if False else None
# better: get coefficient of t^d as poly in B
Pt = sp.Poly(num, t)
for (dexp,), c in Pt.terms():
    tlayer = dexp - 7
    print(f"t^{tlayer} coeff of (2*B*Jsub): {sp.factor(sp.Poly(c, B).as_expr())}")
