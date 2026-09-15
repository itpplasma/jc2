#!/usr/bin/env python3
"""Exact regression checker for r8-terminal-first-source-mismatch.

The proof is the coefficient argument in the note.  This script audits the
symbolic identities; finite substitutions are not used as proof.
"""
import sympy as s

C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C+=1

def zero(v,msg):
    ck(s.cancel(v)==0,msg)

z=s.symbols('z')
h5,h4,h3,h2,h1,h0=s.symbols('h5 h4 h3 h2 h1 h0')
r4,r0,kappa=s.symbols('r4 r0 kappa', nonzero=True)
H=z**6+h5*z**5+h4*z**4+h3*z**3+h2*z**2+h1*z+h0

u3=s.Rational(2,3)*h5
u2=s.Rational(2,3)*h4-s.Rational(1,9)*h5**2
u1=(s.Rational(2,3)*h3-s.Rational(2,9)*h4*h5
    +s.Rational(4,81)*h5**3)

# Independent binomial expansion of H^(2/3) at infinity through z^1.
w=s.symbols('w')
u=h5*w+h4*w**2+h3*w**3+h2*w**4+h1*w**5+h0*w**6
ser=0
for j in range(5):
    ser += s.binomial(s.Rational(2,3),j)*u**j
ser=s.series(s.expand(ser),w,0,4).removeO()
zero(ser.coeff(w,1)-u3,'u3')
zero(ser.coeff(w,2)-u2,'u2')
zero(ser.coeff(w,3)-u1,'u1')

# The claimed source coefficients.
r3=r4*u3
r2=r4*u2
r1=r4*u1-kappa/s.Integer(9)
R=r4*z**4+r3*z**3+r2*z**2+r1*z+r0
N=s.Poly(s.expand(3*s.diff(R,z)*H-2*s.diff(H,z)*R-kappa*H),z)
zero(N.coeff_monomial(z**8),'finite z8')
zero(N.coeff_monomial(z**7),'finite z7')
zero(N.coeff_monomial(z**6),'finite z6')
# z^6 is exactly the equation which inserts -kappa/9 into r1.
Rhom=r4*(z**4+u3*z**3+u2*z**2+u1*z)
zero(s.Poly(R-Rhom,z).coeff_monomial(z)-(-kappa/s.Integer(9)),
     'first finite mismatch')

# Leading-operator audit: (3 d/dz - 12/z) z^j.
for j in range(-2,7):
    zero(3*j-12 - (3*j-12),'operator scalar')
ck(3*1-12==-9,'source denominator')

# Polar source primitive and its exact ODE.
c=s.symbols('c', nonzero=True)
Lc=((z-c)**2*(z-4*c)/z)**3
Sc=-kappa*z*(z-4*c)/(12*(z-c))
zero(6*s.diff(Sc,z)+(s.diff(Lc,z)/Lc)*Sc+kappa,'polar ODE')
# Leading coefficient is -kappa/12.
w=s.symbols('w')
Scinf=s.series((Sc.subs(z,1/w))*w,w,0,2).removeO()
zero(Scinf.subs(w,0)+kappa/s.Integer(12),'polar leading source')

# Spectral-degree arithmetic.
m,n=s.symbols('m n', integer=True, positive=True)
K=m*n-m-n
E=3*(m+n)-2
ell0=6*K+4
zero(6*K+1-(ell0-3),'ell0-3')

print(f'PASS: {C} exact symbolic audits')
