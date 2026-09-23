#!/usr/bin/env python3
"""Exact oracles for the uniform (4,6) cusp ceiling; not a source-adapter review.
Requires SymPy. No finite parameter sweep is used to prove the theorem.
"""
from __future__ import annotations
import json
import sympy as sp

t,s,U,V,A,B,C,D,E,z = sp.symbols('t s U V A B C D E z')
checks = {}
p=t**2+A*t**3+B*t**4
h3=-sp.Rational(2,3)*B*C
h4=(B**2+2*A**2*B)*C
H=sp.Poly(C*p**2+h3*p**3+h4*p**4,t)
assert H.coeff_monomial(t**7)==0
assert H.coeff_monomial(t**8)==0
assert sp.factor(H.coeff_monomial(t**9))==sp.Rational(22,3)*A**3*B*C
checks['jet_obstruction']='22*A**3*B*C/3'

# Independent symmetric divided-difference elimination: no q=H(p) input.
Dp=U+A*(U**2-V)+B*(U**3-2*U*V)
Dq=C*(U**3-2*U*V)+D*(U**4-3*U**2*V+V**2)+E*(U**5-4*U**3*V+3*U*V**2)
res=sp.Poly(sp.resultant(Dp,Dq,V),U)
# On the local conjugate near t=0, U has order two when A != 0.
# Type (2,N), N>=11, would require order_U(res)>=5.
conditions=[res.coeff_monomial(U**j) for j in range(5)]
G=sp.groebner(conditions+[z*A*B*E-1],z,E,D,C,B,A,order='grevlex')
assert list(G)==[sp.Integer(1)]
checks['independent_resultant_saturation']='unit ideal for A*B*E != 0'
checks['resultant_low_coefficients']=[str(sp.factor(c)) for c in conditions]

# Derive the symmetric divided differences independently from polynomials.
q=C*t**4+D*t**5+E*t**6
for poly,expected in [(p,Dp),(q,Dq)]:
    raw=sp.cancel((poly-poly.subs(t,s))/(t-s))
    assert sp.expand(raw-expected.subs({U:t+s,V:t*s}))==0
checks['symmetric_difference_identities']=True

# Independent sharpness control: common-field gcd, unique origin preimage,
# and order of the full divided-difference resultant, not a truncated jet.
p0=t**2+t**3+t**4
q0=t**4+2*t**5+sp.Rational(7,3)*t**6
ps=p0.subs(t,s);qs=q0.subs(t,s)
fieldgcd=sp.Poly(ps-p0,s,domain=sp.QQ.frac_field(t)).gcd(sp.Poly(qs-q0,s,domain=sp.QQ.frac_field(t))).monic()
assert fieldgcd.as_expr()==s-t
assert sp.Poly(p0,t).gcd(sp.Poly(q0,t)).monic().as_expr()==t**2
DP=sp.cancel((ps-p0)/(s-t));DQ=sp.cancel((qs-q0)/(s-t))
rr=sp.Poly(sp.resultant(DP,DQ,s),t)
ord0=min(m[0] for m,c in rr.terms())
assert ord0==8
checks['sharp_control']={'field_gcd':str(fieldgcd.as_expr()),'unique_origin_preimage_gcd':'t**2','local_conductor':ord0,'cusp':'(2,9)','infinity_relation':str(2*1*2-3*1*sp.Rational(7,3))}

# Even control: without birationality the high-order even-jet premise holds.
pe=t**2+t**4;qe=t**4+sp.Rational(4,3)*t**6
ge=sp.Poly(pe.subs(t,s)-pe,s,domain=sp.QQ.frac_field(t)).gcd(sp.Poly(qe.subs(t,s)-qe,s,domain=sp.QQ.frac_field(t))).monic()
assert ge.as_expr()==s**2-t**2
checks['nonbirational_control_degree']=ge.degree()

# Fourth-order p case: p=H(q) through t^7 forces odd q coefficients to zero.
a,b,c,d,h3s=sp.symbols('a b c d h3s')
qq=t**2+a*t**3+b*t**4+c*t**5+d*t**6
rem=sp.Poly(qq**2+h3s*qq**3,t)
assert rem.coeff_monomial(t**5)==2*a
assert sp.expand(rem.coeff_monomial(t**7).subs(a,0))==2*c
checks['order_four_case']={'t5':'2*a','t7_after_a_zero':'2*c'}
print(json.dumps({'status':'PASS','scope':'algebraic cusp lemma and controls only','checks':checks},indent=2))
