#!/usr/bin/env python3
"""Exact geometric control: canonical R1 does not imply p-ramification saturation.

Requires Python >=3.10 and SymPy. All assertions are over QQ, not numerical
roots. This checks one explicit polynomial control, not a Keller source,
not universal tube generation, and not a substitute for independent review.
"""
from __future__ import annotations
import json
import platform
import sympy as S

T, U = S.symbols('t u')
P = T**4 + T**3 + T**2
Q = T**5 + S.Rational(1, 2)*T**4
D = 8*T**6+24*T**5+44*T**4+60*T**3+62*T**2+42*T+21
A = 2*T**4+2*T**3+2*T**2+3
B = 4*T**4+5*T**3+3*T**2+3*T

def rem(f: S.Expr, g: S.Expr, variable: S.Symbol = T) -> S.Expr:
    return S.rem(S.Poly(f, variable, domain=S.QQ),
                 S.Poly(g, variable, domain=S.QQ)).as_expr()

def gcd_one(f: S.Expr, g: S.Expr) -> bool:
    return S.Poly(S.gcd(f, g), T).degree() == 0

def jet(f: S.Expr, length: int = 6) -> S.Matrix:
    poly = S.Poly(f, T)
    return S.Matrix([poly.nth(j) for j in range(length)])

def canonical_direction_dimension(p: S.Expr, length: int = 6) -> int:
    # Valid here only for the separately proved A6 local ring, modulo its
    # conductor t^6: span(1,p,p^2). This is not a general singularity routine.
    degree_four = S.Matrix.hstack(*[jet(T**j, length) for j in range(5)])
    local_ring = S.Matrix.hstack(*[jet(p**j, length) for j in range(3)])
    return (degree_four.rank() + local_ring.rank()
            - S.Matrix.hstack(degree_four, local_ring).rank())

def expect_failure(name: str, predicate: bool, receipts: list[str]) -> None:
    if predicate:
        raise AssertionError(f'mutation was not detected: {name}')
    receipts.append(name)

def main() -> None:
    assert S.degree(P,T)==4 and S.degree(Q,T)==5
    assert S.gcd(S.diff(P,T), S.diff(Q,T)) == T
    remainder = S.expand(Q-S.Rational(1,2)*P**2+S.Rational(3,2)*P**3)
    assert all(S.Poly(remainder,T).nth(j)==0 for j in range(7))
    assert S.Poly(remainder,T).nth(7)==S.Rational(7,2)
    assert canonical_direction_dimension(P)==2
    assert jet(Q)==S.Rational(1,2)*jet(P**2)
    assert S.Matrix.hstack(jet(1),jet(P),jet(P**2)).rank()==3

    pp=S.cancel((P-P.subs(T,U))/(T-U))
    qq=S.cancel((Q-Q.subs(T,U))/(T-U))
    actual_resultant=S.factor(S.resultant(pp,qq,U))
    assert S.expand(actual_resultant-T**6*D/8)==0
    assert gcd_one(D,S.diff(D,T)) and D.subs(T,0)!=0
    assert gcd_one(D,A) and gcd_one(D,A*T+B)
    partner=-B/A
    # Exact uniqueness and transversality at all six nonzero double-point
    # parameters; saturation by D makes all needed denominators units.
    for equation in (pp,qq):
        numerator,denominator=S.fraction(S.cancel(equation.subs(U,partner)))
        assert gcd_one(D,denominator) and rem(numerator,D)==0
    determinant=S.diff(P,T)*S.diff(Q,T).subs(T,U)-S.diff(Q,T)*S.diff(P,T).subs(T,U)
    num,den=S.fraction(S.cancel(determinant.subs(U,partner)))
    assert gcd_one(D,num) and gcd_one(D,den)
    # An independent elimination representation confirms unique partners.
    basis=S.groebner([pp,qq],U,T,domain=S.QQ)
    assert len(basis.polys)==2
    assert basis.polys[0].degree(U)==1
    assert basis.polys[1].degree(U)==0
    assert S.Poly(basis.polys[1].as_expr(),T).monic()==S.Poly(T**6*D,T).monic()

    critical=4*T**2+3*T+2
    assert S.expand(S.diff(P,T)-T*critical)==0
    assert S.discriminant(critical,T)==-23
    assert gcd_one(critical,S.diff(Q,T)) and gcd_one(critical,D)
    assert gcd_one(critical,S.diff(P,T,2))
    assert Q.subs(T,-S.Rational(1,2))==0
    assert P.subs(T,-S.Rational(1,2))==S.Rational(3,16)
    assert S.expand(S.diff(Q,T)-T**3*(5*T+2))==0
    assert Q.subs(T,-S.Rational(2,5))==S.Rational(8,3125)

    mutations: list[str]=[]
    expect_failure('alter sextic constant',
                   S.expand(actual_resultant-T**6*(D+1)/8)==0,mutations)
    expect_failure('claim all p-critical points singular',
                   rem(S.diff(Q,T),critical)==0,mutations)
    expect_failure('omit conductor t^5 row',
                   canonical_direction_dimension(P,length=5)==2,mutations)
    expect_failure('add t^3 to q but retain A6 expansion',
                   all(S.Poly(remainder+T**3,T).nth(j)==0 for j in range(7)),mutations)
    expect_failure('allow t^4 as canonical direction',
                   S.Matrix.hstack(jet(1),jet(P),jet(P**2),jet(T**4)).rank()==3,mutations)
    receipt={
      'status':'PASS: exact polynomial R1 control; not a Keller example',
      'python':platform.python_version(),'sympy':S.__version__,
      'degrees':[4,5],'unibranch_type':'A6, semigroup <2,7>',
      'ordinary_nodes':3,'canonical_L0_dimension':2,
      'smooth_p_projection_folds':2,'p_critical_residual_discriminant':-23,
      'resultant':str(actual_resultant),
      'mutations_detected':mutations,
      'scope':'rational identities and gcd/rank certificates only; no universal topology test'
    }
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    main()
