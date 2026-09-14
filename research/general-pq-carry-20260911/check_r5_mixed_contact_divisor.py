#!/usr/bin/env python3
"""R5-1, GPT-6 Astra Pro, 2026-09-14. Standalone exact SymPy oracle.
Predictions frozen before execution: the original square gives the displayed
origin coefficients; theta^2=d/3; no b=0 or non-normalized control is excluded.
Finite examples are regressions, never all-degree certificates. No Groebner
basis, external data, or long-running CAS. Run with Python 3 and SymPy.
"""
import time
import sympy as S

START = time.monotonic()
PASSES = 0
FAILURES = []
y = S.symbols('y')

def check(label, condition):
    global PASSES
    if bool(condition):
        PASSES += 1
        print('PASS', label)
    else:
        FAILURES.append(label)
        print('FAIL', label)

def zero(label, expression):
    check(label, S.cancel(S.expand(expression)) == 0)

def square(q, A, m, b):
    B = m*q/4-b*y/6
    return S.expand(6*(A-q*q/4+B)**2-4*y*A*S.diff(A,y)
                    -6*B**2+b*y*q*q)

def origins():
    a, d, m, b, eta, z, n = S.symbols('a d m b eta z n')
    fd = (6-8*d)*a*a-3*a+S.Rational(3,8)
    theta = S.Rational(1,2)-1/(8*a)
    zero('both leading roots: exact theta identity',
         theta**2-d/3-fd/(24*a*a))
    for k in range(2,6):
        nn = 2*k-1
        q = y**k*(eta+2*y+y*y)
        U = b+z*y**nn
        row = square(q,y*U,0,b).coeff(y,nn+2)
        zero(f'origin row k={k}', row-((2-4*nn)*b*z-3*b*eta**2/2))
        uz = S.solve(row,z)[0]
        zero(f'origin U coefficient k={k}', uz+3*eta**2/(4*(4*k-3)))
        A = y*U.subs(z,uz)
        C = q*q+4*b*y
        tc = S.expand(4*A-C).coeff(y,2*k)/(8*b)
        zero(f'exact nonzero T coefficient k={k}',
             tc+k*eta**2/(2*b*(4*k-3)))
    q2,q3,a3,a4 = S.symbols('q2 q3 a3 a4')
    q = m+q2*y*y+q3*y**3
    A = -m*m/4+b*y+a3*y**3+a4*y**4
    N = S.expand(4*A-(q*q-2*m*q+4*b*y))
    check('m!=0: numerator through degree two vanishes', all(N.coeff(y,i)==0 for i in range(3)))
    zero('m!=0: first possible T coefficient', N.coeff(y,3)/(-2*m*m)+2*a3/(m*m))
    check('m!=0: a3=0 branch retained', N.subs(a3,0).coeff(y,3)==0)

def controls():
    m = S.symbols('m')
    q = y**3+m
    zero('hostile: d=3, b=0 family survives', square(q,-q*q/4,m,0))
    q = y**3
    check('hostile: divisibility without full equation is rejected', square(q,y**6,0,0)!=0)
    x = S.symbols('x')
    C = x*x*y*(y+1)**3
    D = x*y*(y+1)
    bracket = lambda P,Q: S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
    zero('hostile: Abhyankar bracket, not a power claim', bracket(C,D)-C)
    P = x+y**16
    zero('hostile: triangular automorphism survives', bracket(P,y+P*P)-1)
    zero('hostile: composition is Jacobian zero', bracket(P,P*P))

def main():
    origins()
    controls()
    elapsed = time.monotonic()-START
    print(f'SUMMARY: {PASSES} PASS, {len(FAILURES)} FAIL, {elapsed:.3f} seconds')
    if FAILURES:
        raise SystemExit(1)
    if elapsed >= 60:
        raise SystemExit('Runtime contract exceeded')

if __name__ == '__main__':
    main()
