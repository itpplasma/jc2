#!/usr/bin/env python3
"""Exact regressions; not an all-b proof. SymPy only, no Groebner bases.
Predictions, fixed before computation:
P1: direct Jacobians give the scaling W=m*lambda*f*g'-mu*f'*g.
P2: the two b=3,j=2 roots yield polynomial leading faces with J=eta*r,
    but both fail the COMPLETE source eta*(r+v) by -eta*v.
P3: the central coefficient orders add to one; the all-regular and
    source-dominated alternatives have the stated strict integer gaps.
The manuscript proves the universal statements; these are independent
coefficient/Jacobian oracles. Every test raises on failure.
"""
from __future__ import annotations
import time
from math import gcd
import sympy as S

START = time.perf_counter()
COUNT = 0
r, v, z, t = S.symbols('r v z t')

def check(name: str, condition: bool) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError('FAIL ' + name)
    COUNT += 1
    print('PASS ' + name)

def jac(f: S.Expr, g: S.Expr, x: S.Symbol, y: S.Symbol) -> S.Expr:
    return S.expand(S.diff(f, x)*S.diff(g, y)-S.diff(f, y)*S.diff(g, x))

def coeff_power(poly: S.Expr, exponent: S.Expr, length: int) -> list[S.Expr]:
    # Independent binomial expansion from the definition, not an ODE recurrence.
    u = S.Poly(S.expand(poly-1), t, domain="EX")
    power = S.Poly(1, t, domain="EX")
    acc = S.Poly(1, t, domain="EX")
    for j in range(1, length+1):
        power = power*u
        power = S.Poly.from_dict({mon: c for mon, c in power.terms()
                                 if mon[0] <= length}, t, domain="EX")
        acc += power.mul_ground(S.binomial(exponent, j))
    return [S.factor(acc.nth(j)) for j in range(length+1)]

def physical(poly: S.Expr, degree: int, b: int, lam: S.Rational) -> S.Expr:
    ans = 0
    for (i,), a in S.Poly(poly, z).terms():
        power = (b+lam)*i-degree*lam
        if power.q != 1:
            raise ValueError('nonintegral physical lattice')
        ans += a*r**i*v**int(power)
    return S.expand(ans)

def initial_checks() -> None:
    for b, m, n, lam in [(3,5,7,S.Rational(1,2)),
                         (4,7,18,S.Rational(1,2)),
                         (5,9,33,S.Rational(1,2))]:
        # Lattice-compatible arbitrary faces; no source identity is assumed.
        q = int(lam.q)
        f = z**m+2*z**(m-q)+3*z**(m-2*q)
        g = z**n+5*z**(n-q)+7*z**(n-2*q)
        F, G = physical(f,m,b,lam), physical(g,n,b,lam)
        W = S.expand(lam*(m*f*S.diff(g,z)-n*S.diff(f,z)*g))
        for (i,), c in S.Poly(W,z).terms():
            exponent = b-1-(m+n-1)*lam+(b+lam)*i
            check(f'scaling exponent b={b},i={i}', exponent.q == 1)
        expected = sum(c*r**i*v**int(b-1-(m+n-1)*lam+(b+lam)*i)
                       for (i,),c in S.Poly(W,z).terms())
        check(f'direct physical Jacobian b={b}', S.expand(jac(F,G,r,v)-expected)==0)
    for x in [S.Rational(1,5), S.Rational(2,5)]:
        c = coeff_power(1+t+x*t*t,S.Rational(7,5),5)
        check(f'b3 c4 zero x={x}', c[4]==0)
        check(f'b3 c5 nonzero x={x}', c[5]!=0)
        f = z**5+z**3+x*z
        g = z**7+c[1]*z**5+c[2]*z**3+c[3]*z
        F,G = physical(f,5,3,S.Rational(1,2)),physical(g,7,3,S.Rational(1,2))
        eta = -x*c[3]
        check(f'both faces descend x={x}', F.is_polynomial(r,v) and G.is_polynomial(r,v))
        check(f'leading source x={x}', S.expand(jac(F,G,r,v)-eta*r)==0)
        check(f'full-source hostile control x={x}', S.expand(jac(F,G,r,v)-eta*(r+v))==-eta*v)
        check(f'central orders 1,0 x={x}', S.Poly(F,r).nth(1)==x*v and S.Poly(G,r).nth(1)==c[3])
    for b in range(3,13):
        C = b*(b-1)-1
        for m in range(2,b+1):
            q = b-m-1
            check(f'regular-stratum strict gap b={b},m={m}', q<0 or C>b*q)
        for n in range(3,14):
            for m in range(2,n):
                if b>m+n or gcd(m,n)>1:
                    continue
                lam = S.Rational(C,m+n-b+1)
                for a in range(1,b-1):
                    c=b-1-a
                    eF=b*a-(m-a)*lam
                    eG=b*c-(n-c)*lam
                    check(f'order sum b={b},m={m},n={n},a={a}', eF+eG==1)
    try:
        physical(z**5+z**2,5,3,S.Rational(1,2))
    except ValueError:
        check('integrality bridge rejects fractional coefficient',True)
    else:
        check('integrality bridge rejects fractional coefficient',False)
    C=r*r*v*(v+1)**3; D=r*v*(v+1)
    check('Abhyankar J=C not prescribed source',S.expand(jac(C,D,r,v)-C)==0)
    H=r*v**3+1
    check('composition has zero Jacobian',jac(H**2,H**3,r,v)==0)
    P=r+v**3; Q=v+P**2
    check('automorphism has constant source, not shifted source',jac(P,Q,r,v)==1)

if __name__=='__main__':
    initial_checks()
    elapsed=time.perf_counter()-START
    check('runtime below 60 seconds',elapsed<60)
    print(f'PASS ALL {COUNT} checks; {elapsed:.3f} s')
