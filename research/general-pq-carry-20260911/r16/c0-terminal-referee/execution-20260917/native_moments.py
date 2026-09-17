#!/usr/bin/env python3
"""Exact native moment/Faber adapters. No numerical roots and no JC2 claim.

A residue oracle must refer to an actual normalized P-fibre place. A callback
returning arbitrary numbers is not a certificate of such a place.
"""
from __future__ import annotations
from collections.abc import Callable
from functools import lru_cache
import sympy as S

x, y = S.symbols('x y')

def polynomial(expr: S.Expr, variables: tuple[S.Symbol, ...]=(x,y)) -> S.Poly:
    """Reject Laurent/rational source expressions instead of clearing poles."""
    try:
        return S.Poly(S.expand(expr), *variables)
    except S.PolynomialError as exc:
        raise ValueError('literal polynomial input required') from exc

def jac(P: S.Expr, Q: S.Expr) -> S.Expr:
    polynomial(P); polynomial(Q)
    return S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))

def x_primitive(F: S.Expr) -> S.Expr:
    f=polynomial(F)
    return S.Add(*(a*x**(i+1)*y**j/S.Integer(i+1)
                   for (i,j),a in f.terms()))

def native_primitive(P: S.Expr, Q: S.Expr) -> S.Expr:
    """Return R with dR=Q dP+A_{J(P,Q)} dy, by polynomial antiderivatives."""
    polynomial(P); polynomial(Q)
    first=x_primitive(S.expand(Q*S.diff(P,x)))
    boundary=S.expand(Q.subs(x,0)*S.diff(P,y).subs(x,0))
    return S.expand(first+S.integrate(boundary,(y,0,y)))

def moment(P: S.Expr, F: S.Expr, m: int, fibre_value: S.Expr,
           residue: Callable[[S.Expr], S.Expr]) -> S.Expr:
    if not isinstance(m,int) or m<0:
        raise ValueError('m must be a nonnegative integer')
    polynomial(P); polynomial(F)
    return residue(S.expand((P-fibre_value)**m*F))

@lru_cache(maxsize=None)
def steep_monomial_residue(i: int,j: int) -> S.Rational:
    """Lambda(x^i y^j) on x=tau^5 X(tau^9), y=tau^-4,
    X^4+z X-1=0, X(0)=1. Lagrange inversion is proved in the note.
    """
    k=4*(j+1)-5*(i+1)
    if k<0 or k%9:
        return S.S.Zero
    k//=9
    n=i+1
    coeff=S.S.One if k==0 else ((-1)**k*S.Rational(n,n+k)
                                         *S.binomial(S.Rational(n+k,4),k))
    return S.cancel(-S.Rational(4,n)*coeff)

def steep_residue(F: S.Expr) -> S.Expr:
    return S.Add(*(a*steep_monomial_residue(i,j)
                   for (i,j),a in polynomial(F).terms()))

def d1_residue(F: S.Expr, e: int) -> S.Expr:
    """Lambda at x=tau, y=-tau^-e, on x+x^(e+1)y=0."""
    if e<1:
        raise ValueError('positive e required')
    return S.Add(*(a*S.Rational(e*(-1)**j,i+1)
                  for (i,j),a in polynomial(F).terms() if i+1==e*(j+1)))

def faber_basis(P: S.Expr, max_m: int,
                variables: tuple[S.Symbol,S.Symbol]=(x,y)) -> list[S.Expr]:
    """Phi_m=(P^(m/D))_+ for P monic of Y-degree D>=2.
    Exact finite binomial arithmetic; no formal root is a source coordinate.
    """
    X,Y=variables
    pp=polynomial(P,variables)
    d=pp.degree(Y)
    if d<2 or S.Poly(P,Y).LC()!=1:
        raise ValueError('P must be monic of Y-degree >=2')
    if max_m<0:
        raise ValueError('nonnegative max_m required')
    z=S.Symbol('_inverse_Y')
    low=S.Poly(S.expand(z**d*P.subs(Y,1/z)-1),z)
    L={k[0]:v for k,v in low.terms() if k[0]<=max_m and v!=0}
    powers=[{0:S.S.One}]
    def multiply(a,b):
        out={}
        for i,ai in a.items():
            for j,bj in b.items():
                if i+j<=max_m:
                    out[i+j]=out.get(i+j,0)+ai*bj
        return {i:S.expand(v) for i,v in out.items() if v!=0}
    for _ in range(max_m):
        powers.append(multiply(powers[-1],L))
    basis=[]
    for m in range(max_m+1):
        terms=[]
        for k in range(m+1):
            b=S.binomial(S.Rational(m,d),k)
            if b:
                terms.extend(b*v*Y**(m-i) for i,v in powers[k].items() if i<=m)
        basis.append(S.expand(S.Add(*terms)))
    return basis

def faber_coordinates(Q: S.Expr,basis: list[S.Expr],Y: S.Symbol=y) -> list[S.Expr]:
    """Triangular expansion over C[X]; no unjustified scalar-coefficient assumption."""
    if not S.sympify(Q).is_polynomial(*S.sympify(Q).free_symbols):
        raise ValueError("polynomial Q required")
    q=S.Poly(Q,Y)
    if q.degree()>=len(basis):
        raise ValueError('basis too short')
    coeffs=[S.S.Zero]*len(basis)
    for m in reversed(range(len(basis))):
        c=q.nth(m)
        coeffs[m]=c
        q=S.Poly(S.expand(q.as_expr()-c*basis[m]),Y)
    if q.as_expr()!=0:
        raise ArithmeticError('triangular reconstruction failed')
    return coeffs


def descend_vertical_primitive(P: S.Expr, numerator: S.Expr,
                               roots: list[S.Expr], F: S.Expr) -> tuple[S.Expr,S.Expr]:
    """Execute the finite denominator cancellation for a supplied factored b(P).

    Requires the verified equation J(P,numerator)=b(P)*F and scalar fibre
    remainders at every step. This routine does NOT decide that all P-fibres
    are integral, nor accept an arbitrary rational denominator as vertical.
    Return (polynomial Q, invariant correction rho(P)).
    """
    polynomial(P); polynomial(numerator); polynomial(F)
    b=S.prod(P-c for c in roots)
    if S.expand(jac(P,numerator)-b*F)!=0:
        raise ValueError('input primitive identity fails')
    initial=S.cancel(numerator/b)
    G=numerator
    correction=S.S.Zero
    for c in roots:
        quot,rem=S.div(G,P-c,x,y)
        if rem.has(x,y):
            raise ValueError('fibre remainder is not scalar; integral-fibre guard missing')
        correction+=rem/b
        G=S.expand(quot)
        b=S.cancel(b/(P-c))
        if S.expand(jac(P,G)-b*F)!=0:
            raise ArithmeticError('denominator cancellation identity failed')
    polynomial(G)
    correction=S.cancel(correction)
    if S.cancel(initial-G-correction)!=0 or jac(P,G)!=S.expand(F):
        raise ArithmeticError('final primitive identity failed')
    return G,correction
