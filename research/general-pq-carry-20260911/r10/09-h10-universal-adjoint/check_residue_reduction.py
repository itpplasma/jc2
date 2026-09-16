#!/usr/bin/env python3
"""Exact controls for note 05, predicted at commit 4988cef.
No network access. This verifies auxiliary results, not universal H10.
"""
from __future__ import annotations
from math import factorial
import sympy as sp
from check_unit_strip import multiplication, xi, y, kap, eps

COUNT=0


def check(ok: object, label: str) -> None:
    global COUNT
    if not bool(ok):
        raise AssertionError(label)
    COUNT+=1


def eq(a: sp.Expr,b: sp.Expr,label: str) -> None:
    check(sp.cancel(sp.expand(a-b))==0,label)


def residue_covector(H: sp.Expr,g: sp.Expr) -> sp.Expr:
    s=int(sp.degree(g,y))
    r=sp.rem(sp.expand(y**(s-1)*H),g,y)
    return sp.Poly(r,y).nth(s-1)


def check_second_minor() -> None:
    for D,E in [(2,3),(3,4),(4,6),(5,7)]:
        tau=sp.Integer(2)
        A0=tau*y**D+y**2+3*y+1 if D>2 else tau*y**D+3*y+1
        A1=1+y+y**D
        C=sp.diff(A0,y)/(D*tau)
        M=multiplication(A1,C)
        d=D-1
        # Independent residual oracle: perform the first WHOLE source-row division.
        columns=[]
        for j in range(1,d+1):
            H=sp.expand(A1*sp.diff(y**j,y))
            B1=sp.div(H,sp.diff(A0,y),y)[0]
            residual=sp.Poly(sp.expand(H-sp.diff(A0,y)*B1),y)
            columns.append(sp.Matrix([residual.nth(i) for i in range(d)]))
        N=sp.Matrix.hstack(*columns)
        check(N==M*sp.diag(*range(1,d+1)),"exact second pivot block")
        eq(N.det(),M.det()*factorial(d),"source-derived second unit determinant")


def check_common_factor(g: sp.Expr, D: int, I: int, L: int, E: int) -> None:
    s=int(sp.degree(g,y)); tau=sp.Integer(2)
    C1=sp.Integer(1) if D-1==s else y**(D-1-s)+1
    C=sp.expand(g*C1)
    A0=sp.integrate(D*tau*C,y)
    A1=sp.expand(g*(I*tau*y**(D-s)+1))
    A=A0+A1*xi+sum(tau*sp.binomial(I,i)*y**D*xi**i for i in range(2,I+1))
    eq(sp.expand(A).coeff(y,D),tau*(1+xi)**I,"retained complete leading face")
    eq(sp.rem(sp.diff(A0,y),g,y),0,"first derivative divisible by same monic factor")
    eq(sp.rem(A1,g,y),0,"angular derivative divisible by same monic factor")
    eq(residue_covector(kap,g),kap,"normalized COMPLETE source evaluation")
    for j in range(L+1):
        for b in range(E+1):
            B=xi**j*y**b
            H=sp.expand(sp.diff(A,xi)*sp.diff(B,y)-sp.diff(A,y)*sp.diff(B,xi))
            eq(residue_covector(H.coeff(xi,0),g),0,"residue kills EVERY raw coefficient column")
    # Finite coefficient functional equals a direct Laurent expansion at infinity.
    w=sp.symbols("w")
    for b in range(D+E):
        at_infinity=sp.cancel(y**(s-1+b)/g).subs(y,1/w)
        literal=sp.series(at_infinity,w,0,2).removeO().expand().coeff(w,1)
        eq(residue_covector(y**b,g),literal,"finite residue equals literal infinity series")


def main() -> None:
    check_second_minor()
    for s in (1,2,3):
        check_common_factor((y-1)**s,s+2,2,3,s+3)
    # A genuinely nonreduced coefficient family: identities hold before eps**2=0.
    check_common_factor(y**2+eps*y,4,2,3,5)
    # The constant nonzero nilpotent has no positive-degree monic divisor.
    check(sp.rem(eps,eps**2,eps)!=0,"nilpotent coefficient is not silently zero")
    C=y**2
    M=multiplication(eps,C)
    eq(sp.rem(M.det(),eps**2,eps),0,"zero norm need not admit a monic factor lift")
    print(f"RESIDUE / SECOND UNIT MINOR: {COUNT} PASS, 0 FAIL")
    print("H10 remains open on the complete resultant-unit reduced system.")


if __name__=="__main__":
    main()
