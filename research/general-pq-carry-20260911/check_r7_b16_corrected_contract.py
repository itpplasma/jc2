#!/usr/bin/env python3
"""Independent exact checks for the corrected B16 contract.
Predictions, fixed before computation:
  * E = V-A*M, and the original square has low jets 0,0,
    -m*(m*eta+3*mu1), 6*mu0-2*b*eta.
  * Polynomial reconstruction has a p0 numerator constant
    -m*A''(0)/6-mu1; q''(0) cancels.
  * Its rational R is 2*M/(3*q**2), so the full defect is
    E=eta*y**2*(m*q+2*b*y)-3*q**2*(4*A*R-C)/8.
  * The degree-zero linear-A family is a full solution, whereas
    A|V without high rows and a marked-origin translation are controls.
No Groebner basis and no finite check is a universal theorem. Universal
arguments are in docs/b16-corrected-system-contract.md. The oracles start
with the square equation or an independently differentiated bracket.
"""
from __future__ import annotations
import sys
import time
from pathlib import Path
import sympy as s

START = time.monotonic()
COUNT = 0

def check(name: str, value) -> None:
    global COUNT
    if time.monotonic() - START > 55:
        raise RuntimeError('55-second check budget exceeded')
    if not bool(value):
        print('FAIL:', name)
        raise AssertionError(name)
    COUNT += 1
    print('PASS:', name)

def zero(e):
    return s.cancel(e) == 0

y, X = s.symbols('y X')
m, b, eta, mu1, mu0 = s.symbols('m b eta mu1 mu0')

def square(A, q, m=m, b=b, mu1=mu1, mu0=mu0):
    B = m*q/4-b*y/6
    return 6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B**2+b*y*q*q-3*mu1*y*y*q+6*mu0*y**3

# Generic jets are sufficient for the coefficients of y^0,...,y^3;
# the expressions are not copied from the predicted formula.
a3,a4,a5,a6,q2,q3,q4,t = s.symbols('a3 a4 a5 a6 q2 q3 q4 t')
q = m+q2*y**2+q3*y**3+q4*y**4
A = -m*m/4+b*y+eta*y*y+a3*y**3+a4*y**4+a5*y**5+a6*y**6
E = s.Poly(s.expand(square(A,q)),y)
for k, expected in enumerate([0,0,-m*(m*eta+3*mu1),6*mu0-2*b*eta]):
    check(f'original-square jet {k}', zero(E.nth(k)-expected))

# Solve the first three bracket rows directly from an actual polynomial
# pair and derive the fourth-row numerator, retaining the p2 gauge.
p2 = m+t*y+s.Rational(5,2)*q2*y**2+2*q3*y**3+s.Rational(11,6)*q4*y**4
p1 = s.cancel((A+q*p2-3*q*q/4)/y)
q0prime = s.cancel((b-2*p2*s.diff(q,y)-p1+q*s.diff(p2,y)+2*y*s.diff(p1,y))/(3*y))
p0numer = s.expand(2*p2*q0prime+p1*s.diff(q,y)-q*s.diff(p1,y)-mu1)
check('p2 equation with free linear gauge', zero(2*(p2-y*s.diff(p2,y))-(m+q-3*y*s.diff(q,y))))
check('p1 polynomial', s.denom(p1).is_number)
check('q0 derivative polynomial', s.denom(q0prime).is_number)
check('p0 numerator constant: corrected IC', zero(p0numer.subs(y,0)+m*eta/3+mu1))
check('p0 residue independent of q-second-jet', zero(s.diff(p0numer.subs(y,0),q2)))
p0prime = s.cancel(p0numer.subs(mu1,-m*eta/3)/(2*y))
check('p0 derivative polynomial after corrected IC', s.denom(p0prime).is_number)
Q0,P0 = s.symbols('Q0 P0')
Q = X*X*y+X*q+s.integrate(q0prime,y)+Q0
P = X**3*y+X*X*p2+X*p1+s.integrate(p0prime,y)+P0
J = s.Poly(s.expand(s.diff(P,X)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,X)),X)
for k,expected in [(4,y),(3,m),(2,b),(1,-m*eta/3)]:
    check(f'direct reconstructed bracket row {k}',zero(J.nth(k)-expected))
check('direct last bracket defect',zero(square(A,q,mu1=-m*eta/3)+6*y**3*(J.nth(0)-mu0)))

# Abstract functions keep degree unrestricted in the polynomial identities.
af,qf = s.Function('A')(y),s.Function('q')(y)
L = 3*qf*qf-3*m*qf+2*b*y
M = 4*y*s.diff(af,y)-6*af+L
V = 3*qf**4/8-3*m*qf**3/4+3*b*y*qf*qf/2+m*eta*y*y*qf+2*b*eta*y**3
Ef = square(af,qf,mu1=-m*eta/3,mu0=b*eta/3)
check('factorization from original square, abstract functions',zero(Ef-(V-af*M)))
qp = s.cancel((-12*af+8*y*s.diff(af,y)+3*qf*qf+6*y*qf*s.diff(qf,y)-6*m*qf+4*b*y)/(12*y*y))
T = s.diff(qf,y)/qf-2*y*qp/(qf*qf)
R = 1-2*y*T
C = qf*qf-2*m*qf+4*b*y
check('reconstructed R equals 2M/(3q^2)',zero(R-2*M/(3*qf*qf)))
check('full corrected contact defect',zero(Ef-eta*y*y*(m*qf+2*b*y)+s.Rational(3,8)*qf*qf*(4*af*R-C)))
check('eliminated q0-prime agrees with bracket oracle',zero(q0prime-qp.subs({af:A,qf:q}).doit()))

# Exact hostile controls: these are NOT counterexamples to C_d for d>=3.
check('degree-zero full family, including arbitrary b',zero(square(-m*m/4+b*y,m,mu1=0,mu0=0)))
check('monic degree-zero b=1 witness',zero(square(y-s.Rational(1,4),s.Integer(1),m=1,b=1,mu1=0,mu0=0)))
for lam in [-s.Rational(1,4),s.Rational(1,12)]:
    check(f'both degree-three homogeneous roots {lam}',zero(square(lam*y**6,y**3,m=0,b=0,mu1=0,mu0=0)))
check('degree-three GGV family retained',zero(square(-(y**3+m)**2/4,y**3+m,b=0,mu1=0,mu0=0)))
check('A-divides-V control really divides',s.rem(3*y**12/8,y**6,y)==0)
check('A-divides-V control fails full square',not zero(square(y**6,y**3,m=0,b=0,mu1=0,mu0=0)))
check('root translation violates marked linear condition',s.diff((y+1)**3,y).subs(y,0)==3)
# The claim finite over K[b,c] implies b nilpotent is refuted by K[z],
# b=z^p: the monic relation is T^p-b, but no positive power of b vanishes.
z,p = s.symbols('z p')
check('finite-module control has nonnilpotent b',s.Poly((z**5)**4,z).degree()==20)
check('Abhyankar control',zero(s.diff(X**2*y*(y+1)**3,X)*s.diff(X*y*(y+1),y)-s.diff(X**2*y*(y+1)**3,y)*s.diff(X*y*(y+1),X)-X**2*y*(y+1)**3))
print(f'PASS: {COUNT} exact checks; {time.monotonic()-START:.3f} seconds')
