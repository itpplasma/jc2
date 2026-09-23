#!/usr/bin/env python3
"""Cheapest falsifier for the G45 length-1 lower face (analogue of G44 original-frame s.2).
Face R=U^i0 V^j0 (t-1)^D, t=U V^rho (direction (rho,-1)); auxiliary F=U V h(t), weight rho-1;
solve [F,R]=R for polynomial h of degree<=12 (exact linear algebra over Q).
Oracle: G44 (rho=4,R=U^6V^2(t-1)^16) must return h=-(t-1)(11t-13)/52 (reviewed packet)."""
import sympy as sp
U,V,t=sp.symbols('U V t')
def solve(rho,i0,j0,D,deg=12):
    c=sp.symbols(f'c0:{deg+1}'); h=sum(c[k]*t**k for k in range(deg+1))
    T=U*V**rho; R=U**i0*V**j0*(T-1)**D; F=U*V*h.subs(t,T)
    out={}
    for sgn,name in ((1,"F_U R_V - F_V R_U"),(-1,"F_V R_U - F_U R_V")):
        br=sgn*(sp.diff(F,U)*sp.diff(R,V)-sp.diff(F,V)*sp.diff(R,U))-R
        eqs=sp.Poly(sp.expand(br),U,V).coeffs()
        sol=sp.solve(eqs,c,dict=True)
        out[name]=[sp.factor(h.subs(s).subs({ck:0 for ck in c})) for s in sol]
    return out
print("G44 oracle:",solve(4,6,2,16))
print("G45 (3,-1) face U^2 (UV^3-1)^22:",solve(3,2,0,22))
