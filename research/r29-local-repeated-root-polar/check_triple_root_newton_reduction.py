#!/usr/bin/env python3
"""Exact scoped replay for R29 note 05. Not a JC2 proof."""
import sympy as s

u,v,S,z,X,T=s.symbols('u v S z X T')
a,d,e,f,b,lam=s.symbols('a d e f b lam')
C0,C1,C2=s.symbols('C0 C1 C2')

# Opposite face with an actual triple root u=a.
Aglob=s.expand((u-a)**3*((u-a)**3+d*(u-a)**2+e*(u-a)+f))
P=s.Poly(Aglob,u)
co={k:P.coeff_monomial(u**k) for k in range(7)}
a5,a4,a3,a2=co[5],co[4],co[3],co[2]

# Reconstruct packet-13 C and E and solve the low local C jets.
c0,c1,c2=s.symbols('c0 c1 c2')
Cg=c0+c1*u+c2*u**2-2*a4*u**3-2*a5*u**4-2*u**5
Cl=s.expand(Cg.subs(u,a+v))
sol=s.solve([s.Eq(Cl.coeff(v,i),q) for i,q in enumerate((C0,C1,C2))],
            (c0,c1,c2),dict=True)[0]
Cl=s.expand(Cl.subs(sol))
Cexp=(C0+C1*v+C2*v**2+(-2*a**2+2*a*d-2*e)*v**3
      +(2*a-2*d)*v**4-2*v**5)
assert s.expand(Cl-Cexp)==0

Eg=u**4+a5*u**3+a4*u**2-(c2+a3)*u-(c1+a2)
El=s.expand(Eg.subs(sol).subs(u,a+v))
Eexp=((-C1+a*C2+a**4-a**2*e+2*a*f)
      +(-C2-2*a**3+a**2*d-f)*v
      +(3*a**2-2*a*d+e)*v**2+(-2*a+d)*v**3+v**4)
assert s.expand(El-Eexp)==0

# High-contact local family: B has a double zero and C0=0.
A=s.expand(Aglob.subs(u,a+v))
B=b*v**2
D=lam+a*b-b*v
C=Cexp.subs(C0,0)
Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*Eexp)
F=s.diff(Psi,v)
G=s.expand(4*Psi-S*s.diff(Psi,S))
K=s.cancel(F.subs(S,v*z)/v**2)
H=s.cancel(G.subs(S,v*z)/v**3)
K0=s.factor(K.subs(v,0))
H0=s.factor(H.subs(v,0))
assert s.expand(K0-(3*f+2*b*z+C1*z**2))==0
assert s.expand(H0-(4*f+3*b*z+2*C1*z**2+(lam+a*b)*z**3))==0

# Shared tangent z=w parameterization and simple/repeated split.
w=s.symbols('w', nonzero=True)
C1w=(-2*b*w-3*f)/w**2
D0w=(b*w+2*f)/w**3
lamw=s.factor(D0w-a*b)
assert s.factor(K0.subs({z:w,C1:C1w}))==0
assert s.factor(H0.subs({z:w,C1:C1w,lam:lamw}))==0
der=s.factor(s.diff(K0,z).subs({z:w,C1:C1w}))
assert s.factor(der+2*(b*w+3*f)/w)==0
assert s.factor(s.diff(H0,z).subs({z:w,C1:C1w,lam:lamw})-der)==0

# Simple tangent: normalize f=w=1. Compute the first two Hensel contact
# coefficients by implicit differentiation rather than a long series solve.
subs_simple={f:1,w:1,C1:-2*b-3,lam:2+b-a*b}
Ks=s.factor(K.subs(subs_simple))
Hs=s.factor(H.subs(subs_simple))
pt={v:0,z:1}
Hz=s.diff(Hs,z).subs(pt)
Hv=s.diff(Hs,v).subs(pt)
q1=s.factor(-Hv/Hz)
q2=s.factor(-(s.Rational(1,2)*s.diff(Hs,z,2).subs(pt)*q1**2
              +s.diff(Hs,z,v).subs(pt)*q1
              +s.Rational(1,2)*s.diff(Hs,v,2).subs(pt))/Hz)
k1=s.factor(s.diff(Ks,v).subs(pt)+s.diff(Ks,z).subs(pt)*q1)
assert k1==0
k2=s.factor(s.diff(Ks,z).subs(pt)*q2
            +s.Rational(1,2)*s.diff(Ks,z,2).subs(pt)*q1**2
            +s.diff(Ks,z,v).subs(pt)*q1
            +s.Rational(1,2)*s.diff(Ks,v,2).subs(pt))
P2=(4*C2**2+16*C2*e+12*C2
    +8*a**3*b+24*a**3
    -4*a**2*b*d+8*a**2*b-12*a**2*d+24*a**2
    -8*a*b*d-24*a*d
    +b**2-4*b*d+4*b-12*d
    +16*e**2+24*e+12)
assert s.factor(k2+P2/(4*(b+3)))==0
assert s.factor(s.diff(P2,d)+4*(a+1)**2*(b+3))==0

# Repeated tangent: normalized perfect cube f=w=1 gives
# b=-3,C1=3,D0=-1,lambda=3a-1. Shear X=v-s.
pc={f:1,b:-3,C1:3,lam:3*a-1}
Ppc=s.expand(Psi.subs(pc).subs(v,X+S))
h=lambda i,j:s.expand(Ppc).coeff(X,i).coeff(S,j)
assert h(3,0)==1 and h(2,1)==0 and h(1,2)==0 and h(0,3)==0
A1=s.factor(h(1,3))
p5=s.factor(h(0,5))
p6=s.factor(h(0,6))
assert s.expand(A1-(2*C2+4*e+3))==0
assert s.expand(p5-(-C2-2*a**3+a**2*d-2*a**2+2*a*d+d-2*e-1))==0

# A1=p5=0 gives a!=-1 and the exact d reduction.
C2pc=-2*e-s.Rational(3,2)
p5pc=s.factor(p5.subs(C2,C2pc))
dsol=(4*a**3+4*a**2-1)/(2*(a+1)**2)
assert s.factor(p5pc.subs(d,dsol))==0
A2=s.factor(h(2,2).subs({C2:C2pc,d:dsol}))
B1=s.factor(h(1,4).subs({C2:C2pc,d:dsol}))
C6=s.factor(p6.subs({C2:C2pc,d:dsol}))
assert s.factor(A2-(8*e-3)/2)==0
assert s.factor(B1-2*(2*a**3+2*a**2-2*a*e-2*e-1)/(a+1))==0
assert s.factor(C6+(a**3-a**2-a*e-3*a-e-2)/(a+1))==0

f0=3*T**2+2*A2*T+B1
g0=4*T**3+2*A2*T**2-2*C6
R=s.factor(s.resultant(f0,g0,T))
Rn=s.factor(R*(a+1)**3/2)
Rexpected=(512*a**9 +1536*a**8
-512*a**7*e**2 -576*a**7*e +1302*a**7
-1536*a**6*e**2 -2880*a**6*e -742*a**6
+512*a**5*e**3 -1344*a**5*e**2 -5508*a**5*e -1239*a**5
+2560*a**4*e**3 +576*a**4*e**2 -4500*a**4*e +1149*a**4
+4992*a**3*e**3 +1582*a**3*e**2 -243*a**3*e +2742*a**3
+4736*a**2*e**3 +554*a**2*e**2 +2223*a**2*e +1563*a**2
+2176*a*e**3 -374*a*e**2 +1467*a*e +117*a
+384*e**3 -242*e**2 +297*e -136)
assert s.expand(Rn-Rexpected)==0

print('PASS triple-root Newton reduction')
print('simple tangent: k1=0, k2=-P2/(4(b+3)); repeated tangent reduces to R(a,e)=0')
