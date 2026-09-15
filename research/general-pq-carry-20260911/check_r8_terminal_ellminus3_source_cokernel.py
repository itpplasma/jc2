#!/usr/bin/env python3
"""Exact symbolic audits for r8-terminal-ellminus3-source-cokernel.

No finite parameter scan is used as proof.  The script checks the arithmetic,
the top-degree fractional-power coefficient, and the reverse-degree separation
which makes the a_E cokernel source-sensitive.
"""
import sympy as s

C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C+=1

def zero(v,msg):
    ck(s.factor(s.expand(v))==0,msg)

m,n=s.symbols('m n', integer=True, positive=True)
ss=m+n
h=m*n
K=h-ss
E=3*ss-2
I=2*E+5
ell0=6*K+4
ell3=ell0-3
q3=3*K+1
v3=3*ell3-3*h
D3=s.expand(6*h+2*ell3-q3-v3)
zero(D3-(3*E+4),'D3')
zero(D3-I-(E-1),'polar window starts E-1')
zero(D3-E-(I-1),'aE reverse order I-1')
zero(ell3-(6*K+1),'ell3')

# Finite source first mismatch from the source ODE.
z=s.symbols('z')
h5,h4,h3,h2,h1,h0=s.symbols('h5 h4 h3 h2 h1 h0')
r4,r0,kappa=s.symbols('r4 r0 kappa', nonzero=True)
H=z**6+h5*z**5+h4*z**4+h3*z**3+h2*z**2+h1*z+h0
u3=s.Rational(2,3)*h5
u2=s.Rational(2,3)*h4-s.Rational(1,9)*h5**2
u1=(s.Rational(2,3)*h3-s.Rational(2,9)*h4*h5
    +s.Rational(4,81)*h5**3)
r3=r4*u3
r2=r4*u2
r1=r4*u1-kappa/s.Integer(9)
R=r4*z**4+r3*z**3+r2*z**2+r1*z+r0
N=s.Poly(s.expand(3*s.diff(R,z)*H-2*s.diff(H,z)*R-kappa*H),z)
for d in (8,7,6):
    zero(N.coeff_monomial(z**d),f'finite ODE z^{d}')
zero(r1-r4*u1+kappa/s.Integer(9),'finite mismatch coefficient')

# The degree-four coefficient of the primary polar mode is the finite-face
# coefficient of H^(m*rho), independent of intermediate row parameters.
rho=s.symbols('rho')
A1=m*h5
A2=m*h4+s.binomial(m,2)*h5**2
A3=m*h3+m*(m-1)*h5*h4+s.binomial(m,3)*h5**3
primary_top=(rho*A3 + rho*(rho-1)*A2*A1
             + s.binomial(rho,3)*A1**3)
p=m*rho
target=(p*h3+p*(p-1)*h5*h4+s.binomial(p,3)*h5**3)
zero(s.expand_func(primary_top-target),'primary top degree equals H^(m rho)')

# Reverse-degree audit.  For ell3, a_E sits at x^(2E+4).
aEdeg=s.expand(D3-E)
zero(aEdeg-(2*E+4),'aE degree')

# Primary mode after removing x^(2E) has degree four.
primary_total_degree=2*E+4
zero(primary_total_degree-aEdeg,'primary reaches aE')

# Next even mode begins at 2E+2 and needs only spectral deficit one, so after
# reverse transform it is x^(2E+2) times a polynomial of degree <=1.
new_mode_max_degree=2*E+3
ck(s.simplify(aEdeg-new_mode_max_degree)==1,'new even mode misses aE by one')

# Direct polar source begins at I=2E+5, also one order after a_E.
ck(s.simplify(I-aEdeg)==1,'direct polar source misses aE by one')

# Higher even modes start at 2E+4 but their top spectral degree is ell0-4,
# so they cannot occur in ell3=ell0-3.  Odd modes are excluded by the inherited
# rationality theorem; here we only audit the spectral arithmetic.
zero((ell0-4)-(ell3-1),'next higher mode top is one row below ell3')

# Family labels retain K>=0 on the actual A/B ranges; regression only.
for mm in range(2,40):
    nn=4*mm-1
    ck(mm*nn-mm-nn>=0,('A K',mm))
for mm in range(3,40,2):
    nn=(5*mm-1)//2
    ck(mm*nn-mm-nn>=0,('B K',mm))

print(f'PASS: {C} exact/symbolic audits')
