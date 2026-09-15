#!/usr/bin/env python3
"""Independent exact checker for R9-04 H5 repair.

Starts from original plane monomials x^a y^b = u^a t^(2a-b),
then substitutes the finite and polar charts coefficientwise.
No Groebner bases, no floating point, no imported R8/R9 checker formulas.
Finite samples are regression evidence only; the accompanying markdown proves
the universal identities symbolically.
"""
from math import comb, ceil
from fractions import Fraction
import sympy as s
from time import perf_counter

START=perf_counter()
COUNT=0

def req(ok,label):
    global COUNT
    if not bool(ok):
        raise AssertionError("FAIL: "+label)
    COUNT += 1
    if perf_counter()-START > 45:
        raise TimeoutError("45-second checker cap")

def add(d,k,v):
    d[k]=d.get(k,0)+v
    if d[k]==0:
        del d[k]

def row_params(h,ell):
    q=max(0,ceil(ell/2))
    v=max(0,3*ell-3*h)
    D=6*h+2*ell-q-v
    base=3*h-3*ell+v
    return q,v,D,base

def original_plane_basis(h,ell,r):
    q,v,D,base=row_params(h,ell)
    out={}
    for k in range(v+r+1):
        i=q+k
        b=2*i-ell
        add(out,(i,b),(-1)**(v+r-k)*comb(v+r,k))
    return out

def finite_from_plane(h,ell,r):
    out={}
    for (a,b),c in original_plane_basis(h,ell,r).items():
        req(2*a-b==ell,"finite spectral exponent")
        shift=3*h-6*a+3*b
        for j in range(a+1):
            add(out,shift+j,c*comb(a,j))
    return out

def finite_expected(h,ell,r):
    q,v,D,base=row_params(h,ell)
    out={}
    for j in range(q+1):
        add(out,base+r+j,comb(q,j))
    return out

def polar_from_plane(h,ell,r):
    out={}
    for (a,b),c in original_plane_basis(h,ell,r).items():
        req(2*a-b==ell,"polar spectral exponent")
        power=6*h+3*a-2*b
        add(out,power,c)
    return out

def polar_expected(h,ell,r):
    q,v,D,base=row_params(h,ell)
    out={}
    for j in range(v+r+1):
        add(out,D-r+j,(-1)**j*comb(v+r,j))
    return out

pairs=[(2,7),(3,7),(3,11),(5,12)]
for m,n in pairs:
    h=m*n; K=h-m-n; E=3*(m+n)-2; I=2*E+5; ell3=6*K+1
    q,v,D,base=row_params(h,ell3)
    req(D==3*E+4,f"{m,n} D3")
    req(D-E==I-1,f"{m,n} one-order lag")
    req(base==0,f"{m,n} base3")
    for r in sorted({0,1,E-1,E,D}):
        req(finite_from_plane(h,ell3,r)==finite_expected(h,ell3,r),
            f"{m,n} original-plane finite r={r}")
        req(polar_from_plane(h,ell3,r)==polar_expected(h,ell3,r),
            f"{m,n} original-plane polar r={r}")

x,e=s.symbols("x e")
rho=s.symbols("rho")
a10,a11=s.symbols("a10 a11")
a20,a21,a22,a23=s.symbols("a20 a21 a22 a23")
a30,a31,a32,a33,a34=s.symbols("a30 a31 a32 a33 a34")
P1=a10*e+a11*(1-e)
P2=a20*e**3+a21*e**2*(1-e)+a22*e*(1-e)**2+a23*(1-e)**3
P3=a30*e**4+a31*e**3*(1-e)+a32*e**2*(1-e)**2+a33*e*(1-e)**3+a34*(1-e)**4
Q1=s.cancel((1+x)*P1.subs(e,x/(1+x)))
Q2=s.cancel((1+x)**3*P2.subs(e,x/(1+x)))
Q3=s.cancel((1+x)**4*P3.subs(e,x/(1+x)))
req(s.expand(Q1)==a10*x+a11,"Q1 reversal")
req(s.expand(Q2)==a20*x**3+a21*x**2+a22*x+a23,"Q2 reversal")
req(s.expand(Q3)==a30*x**4+a31*x**3+a32*x**2+a33*x+a34,"Q3 reversal")
primary=s.expand(rho*Q3+rho*(rho-1)*Q2*Q1+s.binomial(rho,3)*(1+x)*Q1**3)
want=rho*a30+rho*(rho-1)*a20*a10+s.binomial(rho,3)*a10**3
req(s.simplify(primary.coeff(x,4)-want)==0,"cubic reaches selected x^4")
secondary=s.expand(x**2*Q1)
req(s.Poly(secondary,x).degree()==3,"secondary max degree three")
req(secondary.coeff(x,4)==0,"secondary misses selected x^4")

z=s.symbols("z")
h5,h4,h3,h2,h1,h0,kappa=s.symbols("h5 h4 h3 h2 h1 h0 kappa")
r4,r3,r2,r1,r0=s.symbols("r4 r3 r2 r1 r0")
H=z**6+h5*z**5+h4*z**4+h3*z**3+h2*z**2+h1*z+h0
R=r4*z**4+r3*z**3+r2*z**2+r1*z+r0
N=s.Poly(s.expand(3*s.diff(R,z)*H-2*s.diff(H,z)*R-kappa*H),z)
u3=s.Rational(2,3)*h5
u2=s.Rational(2,3)*h4-s.Rational(1,9)*h5**2
u1=s.Rational(2,3)*h3-s.Rational(2,9)*h4*h5+s.Rational(4,81)*h5**3
req(s.expand(N.nth(8).subs(r3,r4*u3))==0,"ODE degree-3 homogeneous match")
req(s.expand(N.nth(7).subs({r3:r4*u3,r2:r4*u2}))==0,"ODE degree-2 homogeneous match")
req(s.expand(N.nth(6).subs({r3:r4*u3,r2:r4*u2,r1:r4*u1-kappa/s.Integer(9)}))==0,
    "ODE first inhomogeneous coefficient -kappa/9")

for m,n in pairs:
    h=m*n; K=h-m-n; E=3*(m+n)-2
    rcrit=2*E
    p0=Fraction(6*h-rcrit,6)
    p1=Fraction(6*h-(rcrit+2),6)
    req(p0==Fraction(3*K+2,3),f"{m,n} p0")
    req(p1==Fraction(3*K+1,3),f"{m,n} p1")
    req(6*h-(rcrit+4)==6*K,f"{m,n} later top below ell3")
    req(6*K < 6*K+1,f"{m,n} strict spectral miss")

print(f"PASS: {COUNT} exact checks in {perf_counter()-START:.3f}s")
