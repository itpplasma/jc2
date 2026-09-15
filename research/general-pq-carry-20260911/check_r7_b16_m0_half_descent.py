#!/usr/bin/env python3
"""Exact algebra guard for the m=0 B16 quadratic-cover reduction.

This checker verifies the universal identities symbolically.  The all-degree
factor-allocation argument is in the companion note; finite polynomial tests
here are regressions only and are not the proof of the quantified theorem.
"""
import sympy as s
from time import monotonic

T0=monotonic(); C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C += 1
    print("PASS",msg)

x,z=s.symbols("x z")
F,H=s.Function("F")(x),s.Function("H")(x)
G=F-x*H**2

# Universal normalized equation and the polynomial factorization.
U=s.expand(3*G*(G-1)+x-2*F*(F+x*s.diff(F,x)-1))
K=s.expand(2*x*F*s.diff(F,x)-F**2+F-x-3*x*H**2*(x*H**2-2*F+1))
ck(s.simplify(U+K)==0,"U=0 iff K=0")
L=2*s.diff(F,x)+(1-F)/x+6*H**2
P=1+3*H**2+3*x*H**4
ck(s.simplify(x*(F*L-P)-K)==0,"factor identity x(FL-P)=K")
J=x*H**2
ck(s.expand(4*(3*J**2+3*J+x)-3*((2*J+1)**2-(1-s.Rational(4,3)*x)))==0,
   "quadratic square congruence numerator")

# Pull back x=3/4(1-z^2).
hh=s.symbols("hh")
xz=s.Rational(3,4)*(1-z**2)
Ap=2+3*(1+z)*hh
Am=2+3*(1-z)*hh
Pz=1+3*hh+3*xz*hh**2
ck(s.expand(Ap*Am-4*Pz)==0,"quadratic-cover norm factorization")
ck(s.expand((1-z)*(Ap-2)-(1+z)*(Am-2))==0,
   "reflection compatibility of the square term")

# The linear relation with the Pell factor Y+z.
FF=s.symbols("FF")
Y=2*FF-2*xz*hh-1
Pplus=Y+z
ck(s.expand(Pplus-(2*FF-s.Rational(1,2)*(1-z)*Ap))==0,
   "Pplus=2F-(1-z)Aplus/2")
Pminus=Y-z
ck(s.expand(Pminus-(2*FF-s.Rational(1,2)*(1+z)*Am))==0,
   "reflected Pminus relation")

# Leading degree relation: n=2d-1, r=d-1.
d,a,psi=s.symbols("d a psi", nonzero=True)
n=2*d-1
f=a/psi
h2=s.Rational(1,4)/psi
lead=s.factor((2*n-1)*f**2+6*f*h2-3*h2**2)
Fd=(6-8*d)*a**2-3*a+s.Rational(3,8)
ck(s.factor(lead + Fd/(2*psi**2))==0,
   "leading factor equation is exactly the GGV leading-root equation")

# Degree bookkeeping for d>=2.
for D in range(2,80):
    N=2*D-1; M=D-1
    ck(4*M+1==2*N-1 and 2*M==N-1,
       f"d={D}: cover degrees match n, n-1")
    ck(2*(2*D-1)==4*D-2 and 2*(2*D-2)==4*D-4,
       f"d={D}: pullback degrees")

# Scalar norm square class at x=3/4.
for D in range(2,80):
    N=2*D-1
    ratio=s.factor((s.Rational(3,4)**N) /
                   (s.Rational(3,4)*(s.Rational(3,4)**((N-1)//2))**2))
    ck(ratio==1,f"d={D}: odd-degree norm square-class reduction")

# A finite polynomial oracle: compare U and FL-P coefficientwise for generic
# polynomials at several degrees.  No solution is assumed.
for D in range(2,7):
    M=D-1; N=2*D-1
    fc=s.symbols(f"f2:{N+1}")
    hc=s.symbols(f"h1:{M+1}")
    Fp=1+x+sum(fc[i-2]*x**i for i in range(2,N+1))
    Hp=sum(hc[i-1]*x**i for i in range(1,M+1))
    Gp=Fp-x*Hp**2
    Up=s.expand(3*Gp*(Gp-1)+x-2*Fp*(Fp+x*s.diff(Fp,x)-1))
    Lp=2*s.diff(Fp,x)+(1-Fp)/x+6*Hp**2
    Pp=1+3*Hp**2+3*x*Hp**4
    ck(s.expand(x*(Fp*Lp-Pp)+Up)==0,
       f"d={D}: coefficient oracle for factorization")

elapsed=monotonic()-T0
ck(elapsed<55,"runtime under hard cap")
print(f"{C} PASS, 0 FAIL in {monotonic()-T0:.3f} s")
