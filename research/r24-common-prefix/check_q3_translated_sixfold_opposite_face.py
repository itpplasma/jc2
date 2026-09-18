#!/usr/bin/env python3
"""Exact scoped replay for R27 packet 16. Not a JC2 proof."""
import sympy as s

S,V,U=s.symbols("S V U")
a,b,C0,C1,C2,D0=s.symbols("a b C0 C1 C2 D0")
b0,b1,b2,c0,c1,c2,d0=s.symbols("b0 b1 b2 c0 c1 c2 d0")

# Reconstruct the translated-sixfold specialization from packet 13, then
# localize at the actual root V=U-a.  These identities are part of the check:
# the reduced local family below is not entered independently.
a5=-6*a
a4=15*a**2
a3=-20*a**3
a2=15*a**4
Aglob=(U-a)**6
Bglob=b0+b1*U+b2*U**2
Cglob=c0+c1*U+c2*U**2-2*a4*U**3-2*a5*U**4-2*U**5
Dglob=d0-b2*U
Eglob=U**4+a5*U**3+a4*U**2-(c2+a3)*U-(c1+a2)

sub={
    U:V+a,
    b2:b,
    b1:-2*a*b,
    b0:a**2*b,
    d0:D0+a*b,
    c2:C2+38*a**3,
    c1:C1-2*a*C2-24*a**4,
    c0:C0-a*C1+a**2*C2+6*a**5,
}
A=s.expand(Aglob.subs(sub))
B=s.expand(Bglob.subs(sub))
C=s.expand(Cglob.subs(sub))
D=s.expand(Dglob.subs(sub))
E=s.expand(Eglob.subs(sub))

assert s.expand(A-V**6)==0
assert s.expand(B-b*V**2)==0
assert s.expand(C-(C0+C1*V+C2*V**2-2*a**2*V**3+2*a*V**4-2*V**5))==0
assert s.expand(D-(D0-b*V))==0
assert s.expand(E-(V**4-2*a*V**3+3*a**2*V**2+(-C2-2*a**3)*V+(-C1+a*C2+a**4)))==0
# q=3 residual scalar after B(a)=B'(a)=0:
assert s.expand(((-2*a*b)+(D0+a*b))-(D0-a*b))==0

Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,V)
G=s.expand(4*Psi-S*s.diff(Psi,S))
R=s.Poly(s.expand(s.resultant(F,G,V)),S)

def ck(k):
    return s.factor(R.coeff_monomial(S**k))

# b=0 branch.
assert s.expand(ck(10).subs(b,0)-1492992*C0**5)==0
assert s.expand(ck(12).subs({b:0,C0:0})+32768*C1**6)==0
assert s.expand(ck(15).subs({b:0,C0:0,C1:0})
                -64*D0*(4*C2**3+27*D0**2)**2)==0
assert s.expand(ck(16).subs({b:0,C0:0,C1:0})
                -13824*C2**3*D0**2*a**4)==0
r18a0=ck(18).subs({b:0,C0:0,C1:0,a:0})
target18=256*C2*(2*C2**6+21*C2**3*D0**2+81*D0**4)
assert s.expand(r18a0-target18)==0
assert s.expand(target18.subs(C2**3,-s.Rational(27,4)*D0**2)
                -7776*C2*D0**4)==0

# b!=0 branch: first forced conditions.
assert s.expand(ck(8)-80000*C0*b**6)==0
assert s.expand(ck(9).subs(C0,0)-10000*b**5*(4*D0*b-C1**2))==0
assert s.expand(ck(11).subs({C0:0,C1:0,D0:0})-10000*b**7)==0

# Remaining branch D0!=0, C1!=0.  Write C1=2 b rho and D0=b rho^2,
# then remove the nonzero common scale with a=A*rho^2, b=B*rho^7,
# C2=Y*rho^6.
rho,AA,BB,Y=s.symbols("rho A B Y")
subrho={C0:0,C1:2*b*rho,D0:b*rho**2}
subdim={a:AA*rho**2,b:BB*rho**7,C2:Y*rho**6}
cores=[]
expected=[
    (-10000,5,49),
    (8000,4,48),
    (1200,3,47),
    (32,2,46),
]
for k,(const,pB,pR) in zip((11,12,13,14),expected):
    expr=s.factor(ck(k).subs(subrho).subs(subdim))
    core=s.cancel(expr/(const*BB**pB*rho**pR))
    assert s.denom(core)==1
    cores.append(s.expand(core))

E11=8*AA**3*BB+8*AA**2*BB-BB**2-4*Y**2
E12=(10*AA**3*BB**2-16*AA**3*BB*Y+24*AA**2*BB*Y
     -20*AA*BB**2+7*BB**2*Y-10*BB**2+8*Y**3)
assert s.expand(cores[0]-E11)==0
assert s.expand(cores[1]-E12)==0

GB=s.groebner(cores,Y,BB,AA,order="grevlex",method="f5b")
assert GB.reduce(BB**3)[1]==0
assert any(s.expand(p.as_expr()-BB**3)==0 for p in GB.polys)

print("PASS q=3 translated-sixfold opposite-face exclusion")
print("full A0=(u-a)^6 stratum: order-24 strict-transform condition is impossible")
