#!/usr/bin/env python3
"""Exact controls for R6-1. No Groebner bases or degree extrapolation.
Predictions: the displayed full-residual syzygy; contact pole order 4e;
zero rational homogeneous kernel (proved in the note, not by finite tests).
"""
import time
import sympy as s

START = time.perf_counter()
COUNT = 0
y, x = s.symbols('y x')

def check(label, condition):
    global COUNT
    if not bool(condition):
        raise AssertionError(label)
    COUNT += 1

def zero(label, expr):
    check(label, s.cancel(expr) == 0)

def square(q, A, m, b):
    B = m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B**2+b*y*q*q)

A, Ap, q, m, b, T = s.symbols('A Ap q m b T')
B = m*q/4-b*y/6
E = s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B**2+b*y*q*q)
R = 1-2*y*T
K = q*q-2*m*q+4*b*y-4*A*R
FT = Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
zero('independent-jet full-residual syzygy', E+4*A*y*FT-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*K)
for mm in [0, 2]:
    qq = y**3+mm
    zero('b=0 homogeneous d=3 m='+str(mm), square(qq,-qq**2/4,mm,0))
d, a = s.symbols('d a')
th = s.Rational(1,2)-1/(8*a)
fd = (6-8*d)*a*a-3*a+s.Rational(3,8)
zero('both leading roots', th*th-d/3-fd/(24*a*a))
zero('positive homogeneous leading root', square(y**3,y**6/12,0,0))
check('divisibility-only control is not a solution', square(y**3,y**6,0,0) != 0)
alpha, tau, z = s.symbols('alpha tau z', nonzero=True)
for e in range(1,5):
    zero('contact top pole '+str(e), s.expand(6*(alpha+z)*(tau/z**(2*e))**2*z**(4*e)).subs(z,0)-6*alpha*tau*tau)

def bracket(F,G):
    return s.expand(s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x))
C = x*x*y*(y+1)**3
D = x*y*(y+1)
zero('Abhyankar control', bracket(C,D)-C)
P = x+y**16
Q = y+P**2
zero('triangular automorphism control', bracket(P,Q)-1)
zero('Jacobian-zero composition', bracket(P,P**3))
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
