#!/usr/bin/env python3
"""R6-2 checker. Predictions BEFORE execution:
(1) discriminant 12d; rational-root exception d=3r^2;
(2) original square retains both homogeneous roots and the degree-zero family;
(3) hostile control brackets are C, 0, 1.
Finite examples are regressions, not universal proofs. No Groebner bases.
"""
import signal
import time
import sympy as sp

START = time.monotonic()
COUNT = 0

def timeout_handler(signum, frame):
    raise TimeoutError("58-second checker cap exceeded")

if hasattr(signal, "SIGALRM"):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(58)

def check(name, test):
    global COUNT
    if not bool(test):
        print("FAIL", name)
        raise AssertionError(name)
    COUNT += 1
    print("PASS", name)

def zero(expr):
    return sp.cancel(expr) == 0

def square(q, A, y, m, b, c):
    B = m*q/4-b*y/6
    return (6*(A-q*q/4+B)**2-4*y*A*sp.diff(A,y)-6*B**2
            +b*y*q*q+m*c*y*y*q+2*b*c*y**3)

a, d, th, r = sp.symbols("a d th r")
F = (6-8*d)*a*a-3*a+sp.Rational(3,8)
check("discriminant", sp.discriminant(F,a) == 12*d)
check("theta dictionary", zero(F.subs({d:3*th*th,a:1/(4*(1-2*th))})))
for sign in (-1, 1):
    check("rational exception sign "+str(sign),
          zero(F.subs({d:3*r*r,a:1/(4*(1+sign*2*r))})))
y,x,m,b = sp.symbols("y x m b")
for n in (3,4,7,12,27):
    for root in sp.solve(F.subs(d,n),a):
        check("homogeneous d=%s a=%s"%(n,root),
              zero(square(y**n,root*y**(2*n),y,0,0,0)))
check("degree-zero b-nonzero control",
      zero(square(m,-m*m/4+b*y,y,m,b,0)))
C=x*x*y*(y+1)**3
D=x*y*(y+1)
def bracket(P,Q):
    return sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
check("Abhyankar bracket",zero(bracket(C,D)-C))
P=x+y**5
check("composition control",zero(bracket(P**2,P**3)))
check("automorphism control",zero(bracket(P,y+P**3)-1))
print("SUMMARY: %d PASS, 0 FAIL, %.3f s"%(COUNT,time.monotonic()-START))
