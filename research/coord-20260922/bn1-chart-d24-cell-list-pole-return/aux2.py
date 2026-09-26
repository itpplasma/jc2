#!/usr/bin/env python3
"""Auxiliary test in the fractional ring L^(l): U=w^l, z=w V, face R=U^i0 V^j0 p(z^l),
F = w^e H(z) with (rho,-1)-weight rho-1 (rho=l here): e = l*(rho-1)... computed below.
[F,R]_(U,V) = (F_w R_V - F_V R_w)/(l w^(l-1)). Solve [F,R]=R, H polynomial deg<=40."""
import sympy as sp, sys
w,V=sp.symbols('w V')
def test(l,i0,j0,D,alpha=1,deg=40):
    # weight: w(U)=rho=l, w(V)=-1 -> w(w)=1, z=wV weight 0; F weight rho-1=l-1 -> F=w^(l-1)H(z)
    z=w*V; R=w**(l*i0)*V**j0*(z**l-alpha)**D
    c=sp.symbols(f'c0:{deg+1}'); F=w**(l-1)*sum(c[k]*z**k for k in range(deg+1))
    br=sp.expand((sp.diff(F,w)*sp.diff(R,V)-sp.diff(F,V)*sp.diff(R,w)))
    eq=sp.expand(br-l*w**(l-1)*R)
    sol=sp.solve(sp.Poly(eq,w,V).coeffs(),c,dict=True)
    return [sp.factor(sum(c[k]*sp.Symbol('z')**k for k in range(deg+1)).subs(s).subs({ck:0 for ck in c})) for s in sol]
which=sys.argv[1]
if which=="G44": print("G44 L^(4):",test(4,6,2,16))
if which=="G45": print("G45 L^(3):",test(3,2,0,22))
