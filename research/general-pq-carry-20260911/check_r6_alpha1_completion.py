#!/usr/bin/env python3
"""R6-6 exact checks, checkpoint 1.
Predictions, recorded before execution:
(1) Direct profile linearizations have only the scaling kernel at both b=3
    roots, for j=1,2,3,4,5,11; fixed x_K removes that kernel.
(2) The differential identity for arbitrary A,B gives the stated variation.
(3) The leading faces solve the homogeneous, NOT the complete, source.
No Groebner bases. These regressions do not replace the uniform proofs.
"""
from __future__ import annotations
import time
from math import gcd
import sympy as s

start = time.monotonic()
count = 0
u, r, v, t = s.symbols('u r v t')

def check(name: str, predicate: object) -> None:
    global count
    if not bool(predicate):
        raise AssertionError('FAIL ' + name)
    count += 1
    print('PASS ' + name)

def zero(x: s.Expr) -> bool:
    return s.cancel(x) == 0

def binomial_coefficients(A: s.Expr, exponent: s.Expr, order: int) -> list[s.Expr]:
    # Independent definition: ordinary finite binomial expansion, no ODE recurrence.
    V = s.Poly(A-1, u)
    power = s.Poly(1, u)
    result = s.Poly(0, u)
    for k in range(order+1):
        if k:
            power = power * V
            power = s.Poly.from_dict({(i,): c for (i,), c in power.terms() if i <= order}, u)
        result += power * s.binomial(exponent, k)
    return [s.expand(result.nth(i)) for i in range(order+1)]

def jac(f: s.Expr, g: s.Expr, x: s.Symbol = r, y: s.Symbol = v) -> s.Expr:
    return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))

def test_profiles() -> None:
    x1,x2 = s.symbols('x1 x2')
    for j in (1,2,3,4,5,11):
        m,n = 2*j+1,3*j+1
        nu = s.Rational(n,m)
        A = 1+x1*u+x2*u**2
        coeff = binomial_coefficients(A, nu, 5)
        B = sum(coeff[i]*u**i for i in range(4))
        equations = s.Matrix([coeff[4]])
        matrix = equations.jacobian([x1,x2])
        for sign in (-1,1):
            root = (j+1+sign*s.sqrt(s.Rational(j+1,3)))/(2*m)
            subs = {x1:1,x2:root}
            Af, Bf = s.expand(A.subs(subs)), s.expand(B.subs(subs))
            W = s.simplify(n*s.diff(Af,u)*Bf-m*Af*s.diff(Bf,u))
            gamma = s.simplify(s.expand(W).coeff(u,4))
            check(f'profile j={j} sign={sign}', s.simplify(W-gamma*u**4)==0 and gamma != 0)
            M = matrix.subs(subs).applyfunc(s.simplify)
            check(f'scaling kernel j={j} sign={sign}', (M*s.Matrix([1,2*root])).applyfunc(s.simplify)==s.zeros(1,1))
            # Normalization x2=constant: tangent row (0,1).
            check(f'normalized rank j={j} sign={sign}', s.simplify(M.col_join(s.Matrix([[0,1]])).det()) != 0)
            check(f'gcd/squarefree j={j} sign={sign}', s.gcd(s.Poly(Af,u,extension=True),s.Poly(Bf,u,extension=True)).degree()==0)
    # Direct coefficient-variation oracle, arbitrary symbolic A,B.
    a,b,c,d,eps,n,m = s.symbols('a b c d eps n m')
    A = 1+a*u+b*u**2
    B = 1+c*u+d*u**2+u**3
    da,db,dc,dd,de = s.symbols('da db dc dd de')
    dA = da*u+db*u**2
    dB = dc*u+dd*u**2+de*u**3
    # Multiplicative first variation of A^n/B^m, evaluated with integer
    # powers independently of the rational expression used in the proof.
    RR = ((A+eps*dA)**2/(B+eps*dB)**3)
    direct = s.diff(RR,eps).subs(eps,0)/(A**2/B**3)
    check('rational-map variation identity', zero(direct-(2*dA*B-3*A*dB)/(A*B)))

def test_controls() -> None:
    m,n,j = 5,7,2
    for x in (s.Rational(1,5),s.Rational(2,5)):
        A = 1+u+x*u**2
        coeff = binomial_coefficients(A,s.Rational(n,m),5)
        F = r**5*v**15+r**3*v**8+x*r*v
        G = sum(coeff[h]*r**(n-h*j)*v**(3*(n-h*j)-h) for h in range(4))
        J = jac(F,G)
        eta = s.expand(J).coeff(r,1)
        check(f'face source at {x}', zero(J-eta*r) and eta != 0)
        check(f'face is not full completion at {x}', not zero(J-eta*(r+v)))
    C=r**2*v*(v+1)**3
    D=r*v*(v+1)
    check('Abhyankar source is C, not prescribed source', zero(jac(C,D)-C))
    H=r+v**3
    check('Jacobian-zero composition control', zero(jac(H**2,H**3)))
    check('automorphism control', zero(jac(H,v+H**2)-1))

if __name__ == '__main__':
    test_profiles()
    test_controls()
    elapsed=time.monotonic()-start
    check('under 60 seconds', elapsed < 60)
    print(f'PASS {count} exact checks in {elapsed:.3f}s; no Groebner bases')
