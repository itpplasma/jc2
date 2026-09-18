#!/usr/bin/env python3
"""Exact scoped replay for R29 note 03. Not a JC2 proof."""
import sympy as s

S,V,U,Z=s.symbols("S V U Z")
a,d,e,b,C0,C1,C2,D0=s.symbols("a d e b C0 C1 C2 D0")
b0,b1,b2,c0,c1,c2,d0=s.symbols("b0 b1 b2 c0 c1 c2 d0")

# Packet-13 opposite face with a fourfold root at U=a.
Aglob=s.expand((U-a)**4*((U-a)**2+d*(U-a)+e))
PA=s.Poly(Aglob,U)
a5=PA.coeff_monomial(U**5)
a4=PA.coeff_monomial(U**4)
a3=PA.coeff_monomial(U**3)
a2=PA.coeff_monomial(U**2)

Bglob=b0+b1*U+b2*U**2
Cglob=c0+c1*U+c2*U**2-2*a4*U**3-2*a5*U**4-2*U**5
Dglob=d0-b2*U
Eglob=U**4+a5*U**3+a4*U**2-(c2+a3)*U-(c1+a2)

# Force B0(a)=B0'(a)=0 and use local coefficients C0,C1,C2,D0.
sub={
    U:V+a,
    b2:b, b1:-2*a*b, b0:a**2*b,
    d0:D0+a*b,
    c2:C2+38*a**3-18*a**2*d+6*a*e,
    c1:C1-2*a*C2-24*a**4+14*a**3*d-6*a**2*e,
    c0:C0-a*C1+a**2*C2+6*a**5-4*a**4*d+2*a**3*e,
}
A=s.expand(Aglob.subs(sub))
B=s.expand(Bglob.subs(sub))
C=s.expand(Cglob.subs(sub))
D=s.expand(Dglob.subs(sub))
E=s.expand(Eglob.subs(sub))

assert s.expand(A-V**4*(V**2+d*V+e))==0
assert s.expand(B-b*V**2)==0
assert s.expand(C-(C0+C1*V+C2*V**2
                  +(-2*a**2+2*a*d-2*e)*V**3
                  +(2*a-2*d)*V**4-2*V**5))==0
assert s.expand(D-(D0-b*V))==0
assert s.expand(E-((-C1+a*C2+a**4-a**2*e)
                  +(-C2-2*a**3+a**2*d)*V
                  +(3*a**2-2*a*d+e)*V**2
                  +(-2*a+d)*V**3+V**4))==0
# lambda=b1+d0(global)=D0-a*b
assert s.expand((-2*a*b)+(D0+a*b)-(D0-a*b))==0

Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,V)
G=s.expand(4*Psi-S*s.diff(Psi,S))

# Weight-(1,2) blowup.
K=s.cancel(F.subs(S,V**2*Z)/V**3)
H=s.cancel(G.subs(S,V**2*Z)/V**4)
assert s.expand(K.subs(V,0)-2*(b*Z+2*e))==0
assert s.expand(H.subs(V,0)-(4*e+3*b*Z+2*C0*Z**2))==0

# Exceptional common-root condition C0=b^2/(4e).
Hex=s.factor(H.subs(C0,b**2/(4*e)))
Kex=s.factor(K.subs(C0,b**2/(4*e)))
assert s.factor(Hex.subs(V,0)
                -(b*Z+2*e)*(b*Z+4*e)/(2*e))==0

# First three Hensel contact equations at Z0=-2e/b.
z0=-2*e/b
h0=s.expand(Hex).coeff(V,0)
h1=s.expand(Hex).coeff(V,1)
h2=s.expand(Hex).coeff(V,2)
h3=s.expand(Hex).coeff(V,3)
k0=s.expand(Kex).coeff(V,0)
k1=s.expand(Kex).coeff(V,1)
k2=s.expand(Kex).coeff(V,2)
k3=s.expand(Kex).coeff(V,3)

# Recursive coefficients only as far as needed.
z1=s.factor(-h1.subs(Z,z0)/s.diff(h0,Z).subs(Z,z0))
L1=s.factor(s.diff(k0,Z).subs(Z,z0)*z1+k1.subs(Z,z0))
target1=-3*(4*C1*e**2+b**2*d)/b**2
assert s.factor(L1-target1)==0

C1sol=-b**2*d/(4*e**2)
z1=s.factor(z1.subs(C1,C1sol))
z2sym=s.symbols("z2")
zs=z0+z1*V+z2sym*V**2
htr=s.expand((h0+V*h1.subs(C1,C1sol)+V**2*h2).subs(Z,zs))
z2=s.factor(s.solve(htr.coeff(V,2),z2sym)[0])
ktr=s.expand((k0+V*k1.subs(C1,C1sol)+V**2*k2).subs(Z,zs))
L2=s.factor(ktr.coeff(V,2).subs(z2sym,z2))
target2=2*(-4*C2*b*e**3+8*D0*e**4+b**3*d**2-b**3*e)/(b**3*e)
assert s.factor(L2-target2)==0

C2sol=s.factor((8*D0*e**4+b**3*d**2-b**3*e)/(4*b*e**3))
z2=s.factor(z2.subs(C2,C2sol))
z3sym=s.symbols("z3")
zs=z0+z1*V+z2*V**2+z3sym*V**3
htr=s.expand((h0+V*h1.subs(C1,C1sol)
              +V**2*h2.subs({C1:C1sol,C2:C2sol})
              +V**3*h3).subs(Z,zs))
z3=s.factor(s.solve(htr.coeff(V,3),z3sym)[0])
ktr=s.expand((k0+V*k1.subs(C1,C1sol)
              +V**2*k2.subs({C1:C1sol,C2:C2sol})
              +V**3*k3).subs(Z,zs))
L3=s.factor(ktr.coeff(V,3).subs(z3sym,z3))
target3=(8*D0*d*e**4+8*a**2*b*e**4-8*a*b*d*e**4
         -b**3*d**3+2*b**3*d*e)/(b**3*e**2)
assert s.factor(L3-target3)==0

# [4,2] dimensionless specialization after L1=L2=L3=0.
AA,BB=s.symbols("A B")
subs42={
    a:AA, d:s.Integer(1), e:s.Rational(1,4), b:BB,
    C0:BB**2,
    C1:-4*BB**2,
    C2:-(AA**2-AA-40*BB**2)/2,
    D0:-BB*(AA**2-AA-16*BB**2),
}
P42=s.expand(Psi.subs(subs42))
F42=s.diff(P42,V)
G42=s.expand(4*P42-S*s.diff(P42,S))
K42=s.cancel(F42.subs(S,V**2*Z)/V**3)
H42=s.cancel(G42.subs(S,V**2*Z)/V**4)

# Hensel branch at Z=-1/(2B), through order 5.
zser=-s.Rational(1,2)/BB
for n in range(1,6):
    zn=s.symbols("zz%d"%n)
    expr=s.expand(H42.subs(Z,zser+zn*V**n))
    coeff=s.factor(expr.coeff(V,n))
    soln=s.factor(s.solve(coeff,zn)[0])
    zser=s.expand(zser+soln*V**n)

Kser=s.expand(K42.subs(Z,zser))
for n in range(1,5):
    assert s.factor(Kser.coeff(V,n))==0

P5=(AA**4+32*AA**2*BB**2+32*AA*BB**2
    -4096*BB**4+12*BB**2)
assert s.factor(Kser.coeff(V,5)+P5/(16*BB**4))==0

# Exact resultant elimination.  A nu>=17 branch must in particular kill
# these low coefficients.
R=s.Poly(s.expand(s.resultant(K42,H42,Z)),V)
c11=s.factor(R.coeff_monomial(V**11))
c12=s.factor(R.coeff_monomial(V**12))
Q11=(74*AA**3-1760*AA**2*BB**2+15*AA**2
     -3424*AA*BB**2+6*AA+141312*BB**4+164*BB**2)

rem11=s.Poly(c11,AA,domain=s.QQ.frac_field(BB)).rem(
    s.Poly(P5,AA,domain=s.QQ.frac_field(BB))).as_expr()
assert s.factor(rem11+512*BB**8*Q11)==0

GB=s.groebner([P5,Q11,c12],AA,BB,order="lex",domain=s.QQ)
basis=[s.factor(p.as_expr()) for p in GB.polys]
assert basis==[AA,BB**2]

print("PASS R29 [4,2] exclusion")
print("high-contact ideal forces B=0; legal [4,2] branch has B!=0")
