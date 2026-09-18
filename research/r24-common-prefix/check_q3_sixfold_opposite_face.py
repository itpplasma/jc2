#!/usr/bin/env python3
"""Exact scoped replay for R27 packet 14. Not a JC2 proof."""
import sympy as s

S,U=s.symbols("S U")
b0,b1,b2,c0,c1,c2,d0=s.symbols("b0 b1 b2 c0 c1 c2 d0", nonzero=False)

A=U**6
B=b0+b1*U+b2*U**2
C=c0+c1*U+c2*U**2-2*U**5
D=d0-b2*U
E=U**4-c2*U-c1
Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,U)
G=s.expand(4*Psi-S*s.diff(Psi,S))
R=s.Poly(s.expand(s.resultant(F,G,U)),S)

def ck(k):
    return s.expand(R.coeff_monomial(S**k))

assert ck(5)==11337408*b0**5
assert s.expand(ck(6).subs(b0,0)+537824*b1**6)==0
assert s.expand(ck(8).subs({b0:0,b1:0})-80000*b2**6*c0)==0
assert s.expand(ck(9).subs({b0:0,b1:0,c0:0})
                -10000*b2**5*(4*b2*d0-c1**2))==0

# b2=0 branch.
z={b0:0,b1:0,b2:0}
assert s.expand(ck(10).subs(z)-1492992*c0**5)==0
assert s.expand(ck(12).subs({**z,c0:0})+32768*c1**6)==0
assert s.factor(ck(15).subs({**z,c0:0,c1:0})
                -64*d0*(4*c2**3+27*d0**2)**2)==0
r18=s.factor(ck(18).subs({**z,c0:0,c1:0}))
target18=256*c2*(2*c2**6+21*c2**3*d0**2+81*d0**4)
assert s.expand(r18-target18)==0
r18_on=s.factor(target18.subs(c2**3,-s.Rational(27,4)*d0**2))
assert s.expand(r18_on-7776*c2*d0**4)==0

# b2!=0 branch after the forced c0=0 and c1^2=4 b2 d0.
q={b0:0,b1:0,c0:0,b2:c1**2/(4*d0)}
e11=625*c1**8*(c1**6+256*c2**2*d0**4)/(1024*d0**7)
e12=125*c1**6*(7*c1**6*c2+512*c2**3*d0**4-640*d0**6)/(64*d0**6)
e13=75*c1**4*(103*c1**6*c2**2+800*c1**3*d0**4
              +2048*c2**4*d0**4+23040*c2*d0**6)/(64*d0**5)
assert s.cancel(ck(11).subs(q)-e11)==0
assert s.cancel(ck(12).subs(q)-e12)==0
assert s.cancel(ck(13).subs(q)-e13)==0

# Under r11=r12=0, the r13 bracket forces c1^3=-44*c2*d0^2,
# whose square contradicts c1^6=-256*c2^2*d0^4.
br13=103*c1**6*c2**2+800*c1**3*d0**4+2048*c2**4*d0**4+23040*c2*d0**6
reduced=s.expand(br13.subs(c1**6,-256*c2**2*d0**4)
                         .subs(c2**4,-s.Rational(1,2)*c2*d0**2))
assert s.factor(reduced-800*d0**4*(c1**3+44*c2*d0**2))==0
assert s.expand(((-44*c2*d0**2)**2)-(-256*c2**2*d0**4))==2192*c2**2*d0**4

print("PASS q=3 sixfold opposite-face exclusion")
print("selected resultant coefficients force contradiction when lambda=d0 is nonzero")
