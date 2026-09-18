#!/usr/bin/env python3
"""Exact scoped replay for R29 note 06. Not a JC2 proof."""
import sympy as s

v,S,z,X,T=s.symbols('v S z X T')
a,d,e,f,b,lam=s.symbols('a d e f b lam')
C0,C1,C2=s.symbols('C0 C1 C2')

# Literal note-05 triple-root local family.
A=v**3*(v**3+d*v**2+e*v+f)
B=b*v**2
C=(C0+C1*v+C2*v**2+(-2*a**2+2*a*d-2*e)*v**3
   +(2*a-2*d)*v**4-2*v**5)
E=((-C1+a*C2+a**4-a**2*e+2*a*f)
   +(-C2-2*a**3+a**2*d-f)*v
   +(3*a**2-2*a*d+e)*v**2+(-2*a+d)*v**3+v**4)
D=lam+a*b-b*v
Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)

# Perfect-cube branch from note 05: f=w=1, b=-3, C1=3,
# lambda=3a-1, then A1=p5=0 fixes C2 and d.
pc={f:1,b:-3,C1:3,lam:3*a-1,C0:0}
Ppc=s.expand(Psi.subs(pc).subs(v,X+S))
C2pc=-2*e-s.Rational(3,2)
dpc=(4*a**3+4*a**2-1)/(2*(a+1)**2)
Ppc=s.expand(Ppc.subs({C2:C2pc,d:dpc}))

F=s.expand(s.diff(Ppc,X))
Gt=s.expand(4*Ppc-S*s.diff(Ppc,S))
Fb=s.cancel(F.subs(X,S**2*T)/S**4)
Gb=s.cancel(Gt.subs(X,S**2*T)/S**6)

# Coefficients in the second Newton chart.
def coeff(expr,n):
    return s.factor(s.diff(expr,S,n).subs(S,0)/s.factorial(n))
f0,f1,f2=[coeff(Fb,n) for n in range(3)]
g0,g1,g2=[coeff(Gb,n) for n in range(3)]

# Clear only the common harmless denominator a+1 for initial equations.
F0=s.factor(f0*(a+1))
G0=s.factor(g0*(a+1))
assert s.factor(s.diff(g0,T)-2*T*(6*T+8*e-3))==0
L=6*T+8*e-3

# First Hensel determinant on a simple g0 root.
det1=s.factor((f1*s.diff(g0,T)-s.diff(f0,T)*g1)*2*(a+1)**3)
M=s.factor(det1/(3*(a+1)*L))
M_expected=(
 8*T**3*a**2*e+16*T**3*a*e+8*T**3*e
 +12*T**2*a**4+40*T**2*a**3-12*T**2*a**2*e+28*T**2*a**2
 -24*T**2*a*e-6*T**2*a-12*T**2*e-10*T**2
 -4*T*a**4-8*T*a**3+4*T*a**2*e+24*T*a**2
 +8*T*a*e+44*T*a+4*T*e+20*T-8*a**2-12*a-5)
assert s.expand(M-M_expected)==0

# Simple-root higher-contact locus M=0 is zero-dimensional.
GM=s.groebner([F0,G0,M],T,e,a,order='lex')
assert len(GM.polys)==3
assert s.Poly(GM.polys[0].as_expr(),T).degree()==1
assert s.Poly(GM.polys[1].as_expr(),e).degree()==1
P12=s.Poly(GM.polys[-1].as_expr(),a).primitive()[1].as_expr()
P12_expected=(16384*a**12-6144*a**11-215552*a**10-352768*a**9
 +369024*a**8+2088864*a**7+3627064*a**6+3771216*a**5
 +2637344*a**4+1266062*a**3+403503*a**2+77188*a+6715)
assert s.expand(P12-P12_expected)==0

# Second Hensel coefficient, valid when g0' != 0.
g0p=s.diff(g0,T)
t1=s.cancel(-g1/g0p)
t2=s.cancel(-(g2+s.diff(g1,T)*t1+s.diff(g0,T,2)*t1**2/2)/g0p)
k2=s.cancel(f2+s.diff(f1,T)*t1+s.diff(f0,T,2)*t1**2/2+s.diff(f0,T)*t2)
k2num=s.factor(s.together(k2).as_numer_denom()[0])
rem=s.factor(GM.reduce(k2num)[1])
N11=s.Poly(s.together(rem).as_numer_denom()[0],a).primitive()[1].as_expr()
N11_expected=(
 -27917403861365871673344*a**11
 +15958443110848721305600*a**10
 +317196092826124098552832*a**9
 +401216847179657108371200*a**8
 -651199711481208804952704*a**7
 -2552311088648908673278208*a**6
 -3728621922678855498438992*a**5
 -3285312572499628492939108*a**4
 -1902488315127122233306582*a**3
 -715474871693858602279629*a**2
 -158831643221637067833772*a
 -15697924606660377123825)
# primitive() is sign-sensitive only through the chosen leading coefficient.
assert s.expand(N11-N11_expected)==0 or s.expand(N11+N11_expected)==0
assert s.gcd(s.Poly(P12,a),s.Poly(N11,a)).degree()==0

# T=0 common-root branch.
e0=(2*a**3+2*a**2-1)/(2*(a+1))
Q2=4*a**2+6*a+3
assert s.factor(F0.subs({T:0,e:e0}))==0
assert s.factor(G0.subs({T:0,e:e0})+Q2)==0
# Residues of f0' and g1 are nonzero modulo Q2 after legal denominators.
def rem_num(expr,mod):
    num=s.together(expr).as_numer_denom()[0]
    return s.factor(s.rem(s.Poly(num,a),s.Poly(mod,a)).as_expr())
r_f0p=rem_num(s.diff(f0,T).subs({T:0,e:e0}),Q2)
r_g1=rem_num(g1.subs({T:0,e:e0}),Q2)
assert s.gcd(s.Poly(Q2,a),s.Poly(r_f0p,a)).degree()==0
assert s.gcd(s.Poly(Q2,a),s.Poly(r_g1,a)).degree()==0

# L=0 common-root branch: both initial derivatives vanish and f0 divides g0.
GL=s.groebner([F0,G0,L],T,e,a,order='lex')
assert len(GL.polys)==3
P9=s.Poly(GL.polys[-1].as_expr(),a).primitive()[1].as_expr()
P9_expected=(4096*a**9+12288*a**8+8256*a**7-21056*a**6-54192*a**5
 -61008*a**4-42999*a**3-22461*a**2-9189*a-2303)
assert s.expand(P9-P9_expected)==0
assert GL.reduce(s.together(s.diff(f0,T)).as_numer_denom()[0])[1]==0
assert s.gcd(s.Poly(P9,a),s.Poly(Q2,a)).degree()==0

# The weight-(1,2) determinant at this double common root never vanishes.
J=s.factor(g1-2*T*f1)
Jrem=s.factor(GL.reduce(s.together(J).as_numer_denom()[0])[1])
J8=s.Poly(s.together(Jrem).as_numer_denom()[0],a).primitive()[1].as_expr()
J8_expected=(1306624*a**8+6676480*a**7+7420864*a**6-11226496*a**5
 -32908240*a**4-36098272*a**3-22624825*a**2-8847514*a-940849)
assert s.expand(J8-J8_expected)==0 or s.expand(J8+J8_expected)==0
assert s.gcd(s.Poly(P9,a),s.Poly(J8,a)).degree()==0

# Division criterion: gcd degree two occurs only on the same P9 locus.
rem_div=s.rem(s.Poly(G0,T),s.Poly(F0,T)).as_expr()
rp=s.Poly(s.factor(rem_div*9),T)
r1=s.factor(rp.coeff_monomial(T)); r0=s.factor(rp.coeff_monomial(1))
GD=s.groebner([r1,r0],e,a,order='lex')
P9_div=s.Poly(GD.polys[-1].as_expr(),a).primitive()[1].as_expr()
assert s.expand(P9_div-P9)==0

print('PASS triple-root perfect-cube bound')
print('simple common root <=14; T=0 gives 13; double common root gives 14')