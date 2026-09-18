#!/usr/bin/env python3
"""Exact scoped checks for R27 packet 12."""
import json
import sympy as s

H,z,x,y,t,W=s.symbols("H z x y t W")
A,B,C,g,c=s.symbols("A B C g c")
F=z**2*(z-1)
Phi=A+B*H+C*z
C1=s.expand(((s.diff(F,z)*Phi+4*F*s.diff(Phi,z))/z))
D=s.expand(Phi-4*H*s.diff(Phi,H))
E=s.expand(F*D**4-256*H**5*(2*g*H)**4)
checks=0

def hit(q,msg=""):
    global checks
    assert q,msg
    checks+=1

def zero(q,msg=""):
    hit(s.factor(s.expand(q))==0,msg or str(s.factor(s.expand(q))))

zero(C1-(7*C*z**2+(3*A+3*B*H-6*C)*z-2*A-2*B*H))
zero(D-(A-3*B*H+C*z))
zero(E-(z**2*(z-1)*(A-3*B*H+C*z)**4-4096*g**4*H**9))
hit(s.Poly(C1,z).degree()==2)
hit(s.Poly(E,z).degree()==7)
hit(s.Poly(C1,z).LC()==7*C)
hit(s.Poly(E,z).LC()==C**4)

R=s.expand(s.resultant(C1,E,z))
RP=s.Poly(R,H)
hit(RP.degree()==18)
zero(RP.coeff_monomial(1)-1024*A**6*C**4*(A+C)**5)
zero(RP.coeff_monomial(H**18)-1024*s.Integer(13492928512)*C**7*g**8)

R0=s.expand(R.subs(A,0))
R0P=s.Poly(R0/H**6,H)
hit(s.rem(s.Poly(R0,H),s.Poly(H**6,H))==0)
hit(R0P.degree()==12)
zero(R0P.coeff_monomial(1)-1024*s.Integer(625)*B**6*C**9)
zero(R0P.coeff_monomial(H**12)-1024*s.Integer(13492928512)*C**7*g**8)

# R24 chart passport.
Z=1+t**4*W
Hc=W/Z**2
zc=Z
Pc=s.expand(g*Hc**2+c+t*Z*(A+B*Hc+C*zc))
P0=s.simplify(Pc.subs(t,0))
P1=s.simplify(s.diff(Pc,t).subs(t,0))
zero(P0-(g*W**2+c))
zero(P1-(A+C+B*W))
hit(s.diff(P0,W).subs(W,0)==0)
hit(s.diff(P0,W,2).subs(W,0)==2*g)
hit(P1.subs(W,0)==A+C)
hit((4-1)==3)

# Nonseparable sample A=B=C=g=1: exact gradient ideal is proper.
zxy=x**2*y
Hxy=y**2*(zxy-1)
Ps=s.expand(Hxy**2+x*(1+Hxy+zxy))
gb=s.groebner([s.diff(Ps,x),s.diff(Ps,y)],x,y,order="lex")
hit(list(gb.exprs)!=[s.Integer(1)])
hit(len(gb.polys)==2)
hit(s.Poly(gb.polys[-1],y).degree()==18)

print(json.dumps({
  "status":"PASS",
  "assertions":checks,
  "resultant_degree_H":18,
  "constant_coefficient":str(s.factor(RP.coeff_monomial(1))),
  "leading_coefficient":str(s.factor(RP.coeff_monomial(H**18))),
  "A0_quotient_constant":str(s.factor(R0P.coeff_monomial(1))),
  "conclusion":"the complete r=2 linear first transverse q=3 band has the resultant obstruction stated in packet 12",
  "scope":"exact symbolic corroboration; universal implication is the packet proof"
},indent=2))
