#!/usr/bin/env python3
"""Exact scoped replay for R27 note 16. Not a JC2 proof."""
import sympy as s

S,U,V=s.symbols("S U V")
a,b,c0,c1,c2,d0=s.symbols("a b c0 c1 c2 d0")
C0,C1,C2,d=s.symbols("C0 C1 C2 d")

# Start from the literal packet-13 family with A=(U-a)^6 and the forced
# double zero B=b(U-a)^2. No source translation is asserted.
Aorig=s.expand((U-a)**6)
AP=s.Poly(Aorig,U)
a5=AP.coeff_monomial(U**5)
a4=AP.coeff_monomial(U**4)
a3=AP.coeff_monomial(U**3)
a2=AP.coeff_monomial(U**2)
Borig=s.expand(b*(U-a)**2)
Corig=c0+c1*U+c2*U**2-2*a4*U**3-2*a5*U**4-2*U**5
Dorig=d0-b*U
Eorig=U**4+a5*U**3+a4*U**2-(c2+a3)*U-(c1+a2)

# Shift only the local intersection coordinate V=U-a. The first three C
# Taylor coefficients are an invertible reparameterization of c0,c1,c2.
Cshift=s.Poly(s.expand(Corig.subs(U,V+a)),V)
assert Cshift.coeff_monomial(V**3)==-2*a**2
assert Cshift.coeff_monomial(V**4)==2*a
assert Cshift.coeff_monomial(V**5)==-2

C0expr=Cshift.coeff_monomial(1)
C1expr=Cshift.coeff_monomial(V)
C2expr=Cshift.coeff_monomial(V**2)
assert C0expr==-20*a**5+a**2*c2+a*c1+c0
assert C1expr==-52*a**4+2*a*c2+c1
assert C2expr==-38*a**3+c2

# Solve the triangular reparameterization and verify E,D in local variables.
c2back=C2+38*a**3
c1back=s.expand(C1-2*a*c2back+52*a**4)
c0back=s.expand(C0+20*a**5-a**2*c2back-a*c1back)
d0back=d+a*b
subsback={c0:c0back,c1:c1back,c2:c2back,d0:d0back}

Csh=s.expand(Corig.subs(subsback).subs(U,V+a))
Dsh=s.expand(Dorig.subs(subsback).subs(U,V+a))
Esh=s.expand(Eorig.subs(subsback).subs(U,V+a))
Ctarget=C0+C1*V+C2*V**2-2*a**2*V**3+2*a*V**4-2*V**5
Dtarget=d-b*V
Etarget=V**4-2*a*V**3+3*a**2*V**2-(C2+2*a**3)*V+(a**4+a*C2-C1)
assert s.expand(Csh-Ctarget)==0
assert s.expand(Dsh-Dtarget)==0
assert s.expand(Esh-Etarget)==0
# packet-13 lambda=b1+d0; B=b(U-a)^2 has b1=-2ab.
assert s.expand((-2*a*b)+d0back-(d-a*b))==0

A=V**6
B=b*V**2
Psi=s.expand(A+S*B+S**2*Ctarget+S**3*Dtarget+S**4*Etarget)
F=s.diff(Psi,V)
G=s.expand(4*Psi-S*s.diff(Psi,S))
R=s.Poly(s.expand(s.resultant(F,G,V)),S)

def rk(k):
    return s.factor(R.coeff_monomial(S**k))

# b=0 branch.
assert s.factor(rk(10).subs(b,0)-1492992*C0**5)==0
assert s.factor(rk(12).subs({b:0,C0:0})+32768*C1**6)==0
r15b0=s.factor(rk(15).subs({b:0,C0:0,C1:0}))
assert s.expand(r15b0-64*d*(4*C2**3+27*d**2)**2)==0
r16b0=s.factor(rk(16).subs({b:0,C0:0,C1:0}))
assert s.expand(r16b0-13824*C2**3*a**4*d**2)==0
r18_on=s.factor(rk(18).subs({b:0,C0:0,C1:0,a:0,C2**3:-s.Rational(27,4)*d**2}))
assert s.expand(r18_on-7776*C2*d**4)==0

# b!=0 branch: r8,r9 force C0=0 and C1^2=4bd.
assert rk(8)==80000*C0*b**6
assert s.factor(rk(9).subs(C0,0)-10000*b**5*(-C1**2+4*b*d))==0
assert s.factor(rk(10).subs({C0:0,d:C1**2/(4*b)}))==0

# Weighted scaling b=tau^7, a=tau^2 z, C1=tau^8 x,
# C2=tau^6 y, d=tau^9 x^2/4 reconstructs four exact equations.
tau,x,y,z=s.symbols("tau x y z", nonzero=True)
scale={C0:0,b:tau**7,a:tau**2*z,C1:tau**8*x,C2:tau**6*y,d:tau**9*x**2/4}

f11=x**3*z**2-x**2*y**2+4*x*z**3-1
f12=5*x**6+40*x**4*z-96*x**3*y*z**2-64*x**2*y**3+256*x*y*z**3-224*y-320*z**3
f13=(45*x**6*y+25*x**5+160*x**4*y*z+90*x**4*z**4
     +256*x**3*y**2*z**2+200*x**3*z+64*x**2*y**4-240*x**2*z**5
     -256*x*y**2*z**3+960*x*z**2+824*y**2+1920*y*z**3+800*z**6)
f14=(1026*x**7*z**2-2376*x**6*y**2-5750*x**5*y+1044*x**5*z**3
     +1760*x**4*y**2*z+8100*x**4*y*z**4+8099*x**4
     +8320*x**3*y**3*z**2-6000*x**3*y*z+960*x**3*z**4
     +1280*x**2*y**5+800*x**2*y**2*z**2-21600*x**2*y*z**5
     +19560*x**2*z-5120*x*y**3*z**3+206400*x*y*z**2+212800*x*z**5
     +70480*y**3+206400*y**2*z**3+136000*y*z**6-39200*z**2)

assert s.expand(rk(11).subs(scale)+10000*tau**49*f11)==0
assert s.expand(rk(12).subs(scale)+250*tau**48*f12)==0
assert s.expand(rk(13).subs(scale)-150*tau**47*f13)==0
assert s.expand(rk(14).subs(scale)-2*tau**46*f14)==0

GB=s.groebner([f11,f12,f13,f14],y,x,z,order="grevlex")
assert len(GB.polys)==1 and GB.polys[0].as_expr()==1

print("PASS q=3 full sixfold opposite-face exclusion")
print("all root positions a: b=0 coefficient contradiction; b!=0 exact Groebner unit ideal")
