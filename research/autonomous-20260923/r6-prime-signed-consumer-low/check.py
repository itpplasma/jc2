#!/usr/bin/env python3
"""Exact independent curve and orbifold-Euler checks; no cover realization claim."""
import json
from fractions import Fraction as F
import sympy as S
z,t=S.symbols('z t')
# t=z^-1*T(z^3); T^4+4*z^3*T=1, recursively solve coefficients.
a=S.symbols('a1:8'); T=1
for k,c in enumerate(a,1):
    trial=T+c*z**(3*k)
    equation=S.expand(trial**4+4*z**3*trial-1).coeff(z,3*k)
    T+=S.solve(equation,c)[0]*z**(3*k)
p=t**4+4*t
H5=t**10+10*t**7+30*t**4+20*t
H7=t**14+14*t**11+70*t**8+140*t**5+70*t**2
out=[]
for c,f,want in [(S.Integer(1),S.Integer(50),15),(S.Rational(14,5),S.Integer(14),19)]:
    q=H7+c*H5+f*t**2
    # Coefficients of z^exponent in q(t(z)); no q-root algorithm reused.
    coeff={}
    for (power,),value in S.Poly(q,t).terms():
        for (exponent,),v in S.Poly(S.expand(T**power),z).terms():
            e=exponent-power
            if e<=7: coeff[e]=coeff.get(e,0)+value*v
    odd=min(e for e,v in coeff.items() if e%2 and v)
    assert 14+odd==want
    assert S.degree(S.gcd(S.diff(p,t),S.diff(q,t)),t)==1
    assert S.expand(S.monic(S.gcd(p+3,q-q.subs(t,-1)),t)-(t+1)**2)==0
    cusp=S.diff(q,t,3).subs(t,-1)*S.diff(p,t,2).subs(t,-1)-S.diff(q,t,2).subs(t,-1)*S.diff(p,t,3).subs(t,-1)
    assert cusp!=0
    out.append(dict(c=str(c),f=str(f),first_odd_q_exponent=odd,literal_j=want,odd_coefficient=str(coeff[odd]),cusp_determinant=str(cusp)))
# Direct orbifold characteristics, independent of rearranged integer formula.
records=0
for s in list(S.primerange(5,44)):
    for q in range(1,61):
        for r in range(0,61):
            for a2 in (0,1):
                for ap in (0,1):
                    if 1-F(a2,2)-ap*(1-F(1,s)) == (q+r)*F(2-s,2*s)+r:
                        records+=1
                        assert r<q and q!=3*r
assert 1-F(1,2) == 7*F(-5,14)+3 # s7 q4 r3
assert F(7,4)>F(5,3)
print(json.dumps(dict(curves=out,orbifold_records=records,control_s7_q4_r3_ratio='7/4 > 5/3'),indent=2))
