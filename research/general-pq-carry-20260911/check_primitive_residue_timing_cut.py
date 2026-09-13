#!/usr/bin/env python3
"""Exact self-audit of the no-gap residue timing and doubled-factor theorem.

This checks free-function identities over characteristic zero and sharp
scope controls. Finite arithmetic checks do not prove the universal theorem;
its proof is in primitive-residue-timing-cut.md. No JC2 or review claim.
"""
from __future__ import annotations

from math import gcd
import sympy as sp

w, x = sp.symbols("w x")
gamma = sp.Symbol("gamma", nonzero=True)
checks: list[str] = []


def zero(expr: sp.Expr, name: str, *, cubic: bool = False) -> None:
    num, den = sp.fraction(sp.cancel(expr))
    if cubic:
        modulus = sp.Poly(gamma**3-36, gamma)
        num = sp.rem(sp.Poly(sp.expand(num), gamma), modulus).as_expr()
        assert sp.rem(sp.Poly(sp.expand(den), gamma), modulus).as_expr() != 0
    assert num == 0, (name, sp.factor(num))
    checks.append(name)


def identities() -> None:
    H, N, Q, R = [sp.Function(v)(x, w) for v in ("H", "N", "Q", "R")]
    C, F, W = N**2-H*Q, 2*H*R-N*Q/3, Q**2-6*N*R
    # The entire right side has polynomial w-coefficients. Consequently each
    # x-coefficient of the left side has zero finite residues, even when H
    # has moving or repeated roots. No discriminant is inverted.
    lhs = F*sp.diff(H,w)/H-(N*sp.diff(C,w)-2*C*sp.diff(N,w))/(3*H)
    rhs = 2*R*sp.diff(H,w)+(N*sp.diff(Q,w)-2*Q*sp.diff(N,w))/3
    zero(lhs-rhs, "free-function polynomial residue identity")
    zero(H*W+3*N*F+C*Q, "exact third-minor syzygy")

    G, n, f, phi = [sp.Function(v)(w) for v in ("G", "n", "f", "phi")]
    r = n**3/(6*G**2)
    K = n**4/G**3
    zero((n*sp.diff(r,w)-2*r*sp.diff(n,w))/(3*G)
         -sp.diff(K,w)/72+sp.Rational(5,72)*K*sp.diff(G,w)/G,
         "forced-square residue completion")
    zero(f*sp.diff(G,w)/G-(n*sp.diff(r,w)-2*r*sp.diff(n,w))/(3*G)
         -(f+sp.Rational(5,72)*K)*sp.diff(G,w)/G+sp.diff(K,w)/72,
         "completed invariant has zero logarithmic residues")

    D,T,S = [sp.Function(v)(w) for v in ("D","T","S")]
    G,n,q,r = D*T**3,gamma**2*D*T**2*S/6,gamma*D*T*S**2,D*S**3
    f = phi-sp.Rational(5,72)*n**4/G**3
    W0 = -(3*n*f+q*r)/G
    claimed = -gamma**2*S*phi/(2*T)+gamma*D*S**5/(4*T**2)
    zero(n**4/G**3-gamma**2*D*S**4/T,
         "saturated completion", cubic=True)
    zero(W0-claimed, "no-gap third-minor coefficient", cubic=True)
    zero(4*T**2*claimed-gamma*D*S**5+2*gamma**2*S*T*phi,
         "branch-free doubled-factor identity")



def upstream_transport() -> None:
    # Independently replay the upstream identity consumed by the new proof.
    d,r,j=sp.symbols("delta rho j")
    H,N,F,C=[sp.Function(v)(x,w) for v in ("H","N","F","C")]
    Q=(N**2-C)/H
    R=(F+N*Q/3)/(2*H)
    def bracket(H,N,Q,R):
        return ((x*sp.diff(N,x)+(r-2*d)*N)*sp.diff(Q,w)
                -sp.diff(N,w)*(x*sp.diff(Q,x)+(2*r-3*d)*Q)
                -2*((x*sp.diff(H,x)-d*H)*sp.diff(R,w)
                    -sp.diff(H,w)*(x*sp.diff(R,x)+(3*r-4*d)*R)))
    transport=(d-x*sp.diff(H,x)/H)*sp.diff(F,w)+(x*sp.diff(F,x)+(3*r-5*d)*F)*sp.diff(H,w)/H
    error=((-10*d+6*r)*C*H*sp.diff(N,w)+(5*d-3*r)*H*N*sp.diff(C,w)
           +2*x*C*sp.diff(H,w)*sp.diff(N,x)-2*x*C*sp.diff(H,x)*sp.diff(N,w)
           -3*x*H*sp.diff(C,w)*sp.diff(N,x)+3*x*H*sp.diff(C,x)*sp.diff(N,w)
           +x*N*sp.diff(C,w)*sp.diff(H,x)-x*N*sp.diff(C,x)*sp.diff(H,w))/(3*H**2)
    zero(bracket(H,N,Q,R)-transport-error,"upstream full moving-jet bracket transport")
    k=sp.symbols("k")
    zero(bracket(H,sp.S(0),sp.S(0),-k*x**j/2)+k*(j+3*r-4*d)*x**j*sp.diff(H,w),
         "one permitted remainder-shift normalization")
    G,n=[sp.Function(v)(w) for v in ("G","n")]
    rr=n**3/(6*G**2)
    err=(((-10*d+9*r)*G*rr*sp.diff(n,w)+(5*d-3*r)*G*n*sp.diff(rr,w)-r*n*rr*sp.diff(G,w))/(3*G**2))
    K=sp.Rational(5,72)*n**4/G**3
    zero(err-d*sp.diff(K,w)-(4*r-5*d)*sp.diff(G,w)*K/G,
         "upstream all-moving-jet forced-square row")


def residue_controls() -> None:
    # Repeated-root primitivity, not squarefreeness, is the actual input.
    G = (w-1)**4*(w+2)**5
    a,b = sp.symbols("a b")
    f = a*w+b
    residues = [sp.residue(f*sp.diff(G,w)/G, w, root) for root in (1,-2)]
    zero(residues[0]-4*(a+b), "multiplicity-four logarithmic residue")
    zero(residues[1]-5*(-2*a+b), "multiplicity-five logarithmic residue")
    assert sp.solve(residues, (a,b)) == {a:0,b:0}
    checks.append("no nonconstant affine scalar on two root clusters")
    # A one-root proper power defeats this step: preserve this nonprimitive
    # control rather than falsely claiming all leading polynomials are covered.
    zero(sp.residue(w*sp.diff(w**5,w)/w**5, w, 0),
         "proper-power single-root affine control survives")

    # An arbitrary moving cluster is handled coefficientwise, without taking
    # residues at a fixed root of the deformed polynomial.
    G = w**4*(w-1)**5
    H = G+x*(w+2)+x**2*(w**2+3)
    f = w**2+w+1
    first = sp.cancel((x**3*f*sp.diff(H,w)/H).series(x,0,4).removeO()).expand().coeff(x,3)
    zero(first-f*sp.diff(G,w)/G, "moving-root coefficient extraction")
    # Rational derivatives have zero residue even at poles; no regularity of
    # the uncompleted quartic term is assumed in the coincidence argument.
    K = (w+1)**3/w**4
    zero(sp.residue(sp.diff(K,w), w, 0), "derivative residue vanishes at a pole")


def arithmetic() -> tuple[int,int]:
    primitive_cases = 0
    for m1 in range(1,9):
        for m2 in range(1,9):
            if gcd(m1,m2) != 1:
                continue
            for den in range(1,9):
                for num in range(1,den*5):
                    if num*m1 % den == 0 and num*m2 % den == 0:
                        assert num % den == 0
                        primitive_cases += 1
    degrees = 0
    for t in range(1,10):
        for s in range(t):
            for e in range(1,9):
                d=2*t+e
                g,n,q,r=d+3*t,d+2*t+s,d+t+2*s,d+3*s
                assert 5*r>2*g and 5*n>4*g and 5*q>3*g
                degrees += 1
    # Timing equivalence is exact, not an inferred case table.
    for delta in range(1,25):
        for rho in range(1,2*delta):
            N0=5*delta-3*rho
            if N0>0:
                assert (N0<=rho) == (5*delta<=4*rho)
    checks.append("primitive exponents, degree cuts, and timing arithmetic")
    return primitive_cases,degrees


def main() -> None:
    identities()
    upstream_transport()
    residue_controls()
    counts=arithmetic()
    for item in checks:
        print("PASS:",item)
    print(f"Symbolic/control checks: {len(checks)}")
    print(f"Arithmetic cases: {counts[0]} primitive-exponent; {counts[1]} degree")
    print("AUTHOR-PROOF SELF-AUDIT; full JC2 and the remaining early high-degree producer stay OPEN")


if __name__ == "__main__":
    main()
