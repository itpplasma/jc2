#!/usr/bin/env python3
"""Exact symbolic audits for the corrected ell0-3 H5 source cokernel.

The universal arguments are in the note.  This script derives the relevant
identities symbolically, including the family-A reduction modulo its quadratic
relation and coefficientwise positivity after integer shifts.
"""
import sympy as s

C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C+=1

def zero(v,msg):
    ck(s.simplify(v)==0,msg)

def bin3(x):
    return x*(x-1)*(x-2)/6

m,n=s.symbols('m n', integer=True, positive=True)
ss=m+n; h=m*n; K=h-ss
E=3*ss-2; I=2*E+5
ell0=6*K+4; ell3=ell0-3
q3=3*K+1; v3=3*ell3-3*h
D3=s.expand(6*h+2*ell3-q3-v3)
zero(D3-(3*E+4),'D3')
zero(D3-I-(E-1),'polar window starts E-1')
zero(D3-E-(I-1),'aE reverse order I-1')
zero(ell3-(6*K+1),'ell3')

# Exact maximum reversed degrees of the top three size-m spectral deficits.
for j,dj_expected in ((1,1),(2,3),(3,4)):
    qj=3*m-(j//2)                    # ceil((6m-j)/2)
    vj=15*m-3*j
    Dj=s.simplify(18*m-2*j-qj-vj)
    zero(Dj-dj_expected,f'deficit-{j} reverse degree')

# Finite source first mismatch from 3R'-2(H'/H)R=kappa.
z=s.symbols('z')
h5,h4,h3,h2,h1,h0=s.symbols('h5 h4 h3 h2 h1 h0')
r4,r0,kappa=s.symbols('r4 r0 kappa', nonzero=True)
H=z**6+h5*z**5+h4*z**4+h3*z**3+h2*z**2+h1*z+h0
u3=s.Rational(2,3)*h5
u2=s.Rational(2,3)*h4-s.Rational(1,9)*h5**2
u1=(s.Rational(2,3)*h3-s.Rational(2,9)*h4*h5
    +s.Rational(4,81)*h5**3)
r3=r4*u3; r2=r4*u2; r1=r4*u1-kappa/s.Integer(9)
R=r4*z**4+r3*z**3+r2*z**2+r1*z+r0
N=s.Poly(s.expand(3*s.diff(R,z)*H-2*s.diff(H,z)*R-kappa*H),z)
for d in (8,7,6):
    zero(N.coeff_monomial(z**d),f'finite ODE z^{d}')
zero(r1-r4*u1+kappa/s.Integer(9),'finite mismatch coefficient')

# Fractional-power coefficient, and the exact term which misses the a_E degree.
varrho=s.symbols('varrho')
A1=m*h5
A2=m*h4+s.binomial(m,2)*h5**2
A3=m*h3+m*(m-1)*h5*h4+s.binomial(m,3)*h5**3
p=m*varrho
full=s.expand(varrho*A3+varrho*(varrho-1)*A2*A1+bin3(varrho)*A1**3)
target=s.expand(p*h3+p*(p-1)*h5*h4+bin3(p)*h5**3)
zero(full-target,'complete H^(m varrho) deficit-three coefficient')
primary_aE=varrho*A3+varrho*(varrho-1)*A2*A1
zero(full-primary_aE-bin3(varrho)*A1**3,'f1^3 is exactly the omitted degree-three term')

aEdeg=s.expand(D3-E)
zero(aEdeg-(2*E+4),'aE degree')
ck(s.simplify(aEdeg-(2*E+3))==1,'new even mode misses aE by one')
ck(s.simplify(I-aEdeg)==1,'direct polar source misses aE by one')
zero((ell0-4)-(ell3-1),'later mode top is below ell3')

# Family B uniform scalar.
mm=s.symbols('mm', integer=True, positive=True)
rhoB=(15*mm**2-24*mm+7)/(6*mm)
OmegaB=s.factor(s.Rational(1125,14)*mm**3*bin3(rhoB)-s.Rational(1,9))
PB=(9375*mm**5-54375*mm**4+113250*mm**3
    -101850*mm**2+37555*mm-4739)
zero(OmegaB-(5*mm-1)*PB/s.Integer(224),'family B scalar factorization')
u=s.symbols('u', nonnegative=True)
PBshift=s.Poly(s.expand(PB.subs(mm,u+3)),u)
ck(all(c>0 for c in PBshift.all_coeffs()),'family B shifted polynomial positive')

# Family A, both quadratic roots retained symbolically.
b=s.symbols('b')
rhoA=(12*mm**2-18*mm+5)/(3*mm)
r4A_A1cube=-mm**3*(b+4)**3*(2*b-7)/10
OmegaA=s.together(r4A_A1cube*bin3(rhoA)-s.Rational(1,9))
rel=2*b**2-5*b+5
num,den=s.fraction(OmegaA)
rem=s.rem(s.Poly(s.expand(num),b),s.Poly(rel,b)).as_expr()
Am=(6912*mm**6-36288*mm**5+71712*mm**4-66528*mm**3
    +29880*mm**2-6300*mm+500)
Bm=(38592*mm**6-202608*mm**5+400392*mm**4-371448*mm**3
    +166830*mm**2-35175*mm+2785)
zero(s.together(rem/den-(Am*b+Bm)/60),'family A reduction modulo quadratic')
Ashift=s.Poly(s.expand(Am.subs(mm,u+2)),u)
Bshift=s.Poly(s.expand(Bm.subs(mm,u+2)),u)
ck(all(c>0 for c in Ashift.all_coeffs()),'family A coefficient A positive')
ck(all(c>0 for c in Bshift.all_coeffs()),'family A coefficient B positive')

# Regression over actual integer labels; not used as proof.
for mv in range(3,80,2):
    ck(PB.subs(mm,mv)>0,('B regression',mv))
for mv in range(2,80):
    ck(Am.subs(mm,mv)>0 and Bm.subs(mm,mv)>0,('A regression',mv))

print(f'PASS: {C} exact/symbolic audits')
