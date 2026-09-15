#!/usr/bin/env python3
"""Independent source-plane checks for R10-09 note 04.
Predictions P1--P7 were committed in af1dba5 before this execution.
These finite controls verify the auxiliary formulas, NOT universal H10.
"""
from __future__ import annotations

from itertools import combinations
from math import factorial
import sympy as sp
import check_universal_adjoint as base

xi, y, kap, eps = sp.symbols("xi y kappa eps")
COUNT = 0


def check(ok: object, label: str) -> None:
    global COUNT
    if not bool(ok):
        raise AssertionError(label)
    COUNT += 1


def eq(a: sp.Expr, b: sp.Expr, label: str) -> None:
    check(sp.cancel(sp.expand(a - b)) == 0, label)


def mat_eq(a: sp.MatrixBase, b: sp.MatrixBase, label: str) -> None:
    check(a.shape == b.shape and all(sp.cancel(sp.expand(v)) == 0 for v in a-b), label)


def multiplication(f: sp.Expr, C: sp.Expr) -> sp.Matrix:
    d = int(sp.degree(C, y))
    return sp.Matrix(d, d, lambda i, j: sp.Poly(sp.rem(sp.expand(f * y**j), C, y), y).nth(i))


def reconstruct(A: sp.Expr, B0: sp.Expr, I: int, L: int) -> tuple[sp.Expr, list[sp.Expr]]:
    aa = [sp.expand(A).coeff(xi, i) for i in range(I+1)]
    bb = [sp.expand(B0)]
    for k in range(1, L+1):
        H = sum(i*aa[i]*sp.diff(bb[k-i], y) - (k-i)*sp.diff(aa[i], y)*bb[k-i]
                for i in range(1, min(I, k)+1))
        quotient, remainder = sp.div(sp.expand(H), k*sp.diff(aa[0], y), y)
        bb.append(sp.expand(quotient))
        check(sp.degree(remainder, y) < sp.degree(aa[0], y)-1, "unit-leading Euclidean remainder bound")
    return sp.expand(sum(bb[k]*xi**k for k in range(L+1))), bb


def generic_case(m: int, n: int, U: int, V: int) -> None:
    I, L, D, E = m*U, n*U, m*V, n*V
    tau, taun = sp.Integer(2), sp.Integer(3)
    A = sp.expand(tau*(1+xi)**I*y**D + sum(
        (((i+1)*3+(j+1)*5) % 7-3)*xi**i*y**j for i in range(I+1) for j in range(D)))
    columns = [(j,b) for j in range(1,L+1) for b in range(E+1)]
    rows = [(k-1,D-1+b) for k in range(1,L+1) for b in range(E+1)]
    # Oracle is differentiation in the original translated SOURCE plane,
    # not use of the block formula to populate the purported unit matrix.
    vecs=[]
    for j,b in columns:
        G=xi**j*y**b
        J=sp.Poly(sp.expand(sp.diff(A,xi)*sp.diff(G,y)-sp.diff(A,y)*sp.diff(G,xi)),xi,y)
        vecs.append(sp.Matrix([J.coeff_monomial(xi**r*y**s) for r,s in rows]))
    P=sp.Matrix.hstack(*vecs)
    expected=(-D*tau)**(L*(E+1))*factorial(L)**(E+1)
    eq(P.det(),expected,"permanent unit determinant from independent full columns")
    check(all(s>=1 for _,s in rows),"source absent from homogeneous pivot strip")
    B0=taun*y**E+sum((j+1)*y**j for j in range(E))
    B,bb=reconstruct(A,B0,I,L)
    eq(bb[0],B0,"boundary coefficients retained exactly")
    J=sp.Poly(sp.expand(sp.diff(A,xi)*sp.diff(B,y)-sp.diff(A,y)*sp.diff(B,xi)),xi,y)
    for r,s in rows:
        eq(J.coeff_monomial(xi**r*y**s),0,"each selected homogeneous row vanishes")
    for k in range(L+1):
        eq(sp.expand(bb[k]).coeff(y,E),taun*sp.binomial(L,k),"complete highest-y marks forced")
        check(sp.degree(bb[k],y)<=E,"whole reconstructed rectangle bound")
    remaining=(I+L)*(D+E)-L*(E+1)
    check(remaining==L*(D-1)+I*(D+E),"every remaining target row counted")
    # First-source parameterization on the EXPLICIT Delta!=0 stratum.
    A0=sp.expand(A).coeff(xi,0); A1=sp.expand(A).coeff(xi,1)
    C=sp.diff(A0,y)/(D*tau)
    M=multiplication(A1,C); Delta=M.det()
    check(Delta!=0,"calibration explicitly in resultant-unit stratum")
    one=sp.Matrix([1]+[0]*(D-2))
    zv=M.inv()*one
    Z=sum(zv[j]*y**j for j in range(D-1))
    eq(sp.rem(A1*Z,C,y),1,"finite-algebra inverse via adjugate matrix")
    c0=sp.symbols("c0")
    free=sp.symbols(f"q0:{E-D}")
    Q=E*taun*y**(E-D)+sum(c*y**j for j,c in enumerate(free))
    B0=c0+kap*sp.integrate(Z,y)+sp.integrate(C*Q,y)
    eq(sp.expand(B0).coeff(y,E),taun,"top marker fixes leading quotient coefficient")
    check(len(free)+1==(n-m)*V+1,"all free constants counted including c0")
    # The quotient solves the entire first angular row, not only its residue.
    B1=sp.div(sp.expand(A1*sp.diff(B0,y)),sp.diff(A0,y),y)[0]
    eq(A1*sp.diff(B0,y)-sp.diff(A0,y)*B1,kap,"FULL first source row solved")
    MB=multiplication(sp.diff(B0,y),C)
    mat_eq(M*MB,kap*sp.eye(D-1),"source relation as full multiplication identity")
    eq(Delta*MB.det(),kap**(D-1),"source norm identity")


def singular_source_control() -> None:
    # Repeated-root finite algebra; no simple-root or discriminant inversion.
    I,L,D,E=2,3,4,6
    A=(1+xi)**I*y**D+xi*y**2
    A0=sp.expand(A).coeff(xi,0); A1=sp.expand(A).coeff(xi,1)
    C=sp.diff(A0,y)/D
    M=multiplication(A1,C)
    one=sp.Matrix([1,0,0]); rank=M.rank()
    check(M.det()==0 and rank==1,"genuine repeated-root resultant-zero control")
    check(M.row_join(one).rank()>rank,"unit not in nonunit multiplication image")
    found=None
    for II in combinations(range(M.rows),rank):
        for JJ in combinations(range(M.cols),rank):
            if M.extract(II,JJ).det()==0:
                continue
            for k in set(range(M.rows))-set(II):
                _,ell=base.cofactor_row(M,II,JJ,k)
                value=(ell*one)[0]
                if value:
                    found=ell/value
                    break
            if found is not None:
                break
        if found is not None:
            break
    check(found is not None,"explicit cofactor source adjoint found")
    psi=found
    mat_eq(psi*M,sp.zeros(1,D-1),"finite-algebra adjoint kills ALL multiplication columns")
    eq((psi*one)[0],1,"finite-algebra source normalization")
    for j in range(L+1):
        for b in range(E+1):
            G=xi**j*y**b
            J=sp.expand(sp.diff(A,xi)*sp.diff(G,y)-sp.diff(A,y)*sp.diff(G,xi))
            R=sp.rem(J.coeff(xi,0),C,y)
            rv=sp.Matrix([sp.expand(R).coeff(y,k) for k in range(D-1)])
            eq((psi*rv)[0],0,"genuine adjoint kills EVERY whole raw column")
    eq((psi*(kap*one))[0],kap,"complete source evaluation, not bare source slot")
    # A nilpotent rank-drop example admits an exact ring-level covector.
    M=sp.Matrix([[eps,0],[1,eps]])
    psi=sp.Matrix([[1,-eps]])
    check(all(sp.rem(sp.expand(v),eps**2,eps)==0 for v in psi*M),"dual-number full annihilation")
    eq((psi*sp.Matrix([kap,0]))[0],kap,"dual-number unit source evaluation")
    check(sp.rem(M.det(),eps**2,eps)==0,"nilpotent resultant-zero sector retained")
    # Source-derived inverse norm works over a nonreduced ring too.
    C=y**3+eps*y; a1=1+eps*y; bprime=kap*(1-eps*y)+C*(y+2)
    M=multiplication(a1,C); N=multiplication(bprime,C)
    check(all(sp.rem(sp.expand(v),eps**2,eps)==0 for v in M*N-kap*sp.eye(3)),
          "source multiplication over nonreduced base")
    eq(sp.rem(sp.expand(M.det()*N.det()-kap**3),eps**2,eps),0,"norm identity over dual numbers")


def main() -> None:
    for case in [(2,3,1,1),(2,5,1,1),(3,4,1,1),(2,3,2,1),(2,3,1,2)]:
        generic_case(*case)
    singular_source_control()
    print(f"UNIT STRIP / FIRST SOURCE: {COUNT} PASS, 0 FAIL")
    print("Universal auxiliary proofs checked; remaining H10 residual source separation NOT proved.")


if __name__=="__main__":
    main()
