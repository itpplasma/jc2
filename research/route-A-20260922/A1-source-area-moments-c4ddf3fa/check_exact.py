#!/usr/bin/env python3
"""Exact behavioral checks for A1 source-area moments (not a universal proof).

Run: python3 check_exact.py
Requires SymPy. All calculations use QQ (or symbolic rational function fields).
The oracle pulls source primitives back directly, rather than trusting the
closed-form moment expression. Further checks recover residues via modular
inversion and the denominator-descent coefficients via Laurent expansion.
"""
from __future__ import annotations
import hashlib
from pathlib import Path
import sympy as S

s, t, v, z, T, p, c = S.symbols('s t v z T p c')
checks = 0


def require(predicate: bool, label: str) -> None:
    global checks
    if not predicate:
        raise AssertionError(label)
    checks += 1


def zero(expr: S.Expr, label: str) -> None:
    require(S.cancel(expr) == 0, label)


def primitive(poly: S.Expr, var: S.Symbol) -> S.Expr:
    return S.integrate(S.Poly(poly, var).as_expr(), var)


def jac(A: S.Expr, B: S.Expr) -> S.Expr:
    return S.diff(A, s)*S.diff(B, t)-S.diff(A, t)*S.diff(B, s)


def source_moment(P: S.Expr, n: int) -> S.Expr:
    # Coefficient of ds in alpha_n = (integral_0^t P(s,v)^n dv) ds.
    W = primitive(S.expand(P.subs(t, v)**n), v)
    return S.expand(W.subs(v, t)-W.subs(v, 0))


def generic_pullback(W: S.Expr, h: S.Expr, k: int) -> S.Expr:
    # Substitute simultaneously into the ORIGINAL source coefficient W.
    return S.cancel(W.subs({s: T/h, t: z*h**k/T**k}, simultaneous=True)
                    * S.diff(T/h, z))


def residues_mod_h(coefficient: S.Expr, h: S.Expr) -> S.Expr:
    # For a simple h denominator, numerator/h has residue numerator/h' at
    # every root. Compute all root residues together in QQ[z]/(h).
    num, den = S.fraction(S.cancel(coefficient))
    scale = S.cancel(h/den)
    require(not scale.has(z), 'simple denominator must divide h up to scalar')
    inv = S.invert(S.Poly(S.diff(h, z), z), S.Poly(h, z)).as_expr()
    return S.rem(S.Poly(S.expand(num*scale*inv), z), S.Poly(h, z)).as_expr()


def family(h: S.Expr, k: int) -> None:
    a = S.degree(h, z)
    require(a >= 2 and h.subs(z, 0) != 0, 'family entrance')
    require(S.gcd(h, S.diff(h, z)) == 1, 'squarefree h')
    zz = s**k*t
    P = S.expand(s*h.subs(z, zz))
    I = primitive(S.expand(h**(k-1)), z)
    I -= I.subs(z, 0)
    Q = I.subs(z, zz)/P**k
    zero(jac(P, Q)-1, 'actual rational Jacobian')
    require(S.cancel(jac(P, Q+t)-1) != 0, 'mate mutation rejected')
    zero(P.subs(t, 0)-s*h.subs(z, 0), 'old affine-line scope visible')
    # This checks the actual source-to-generic-curve map, not merely a chart.
    zero(P.subs({s: T/h, t: z*h**k/T**k}, simultaneous=True)-T,
         'generic source equation')
    for n in range(k):
        W = source_moment(P, n)
        zero(S.diff(W, t)-P**n, 'primitive two-form identity')
        pulled = generic_pullback(W, h, k)
        J = primitive(S.expand(h**n), z)
        J -= J.subs(z, 0)
        expected = -T**(n-k+1)*S.diff(h,z)*h**(k-n-2)*J
        zero(pulled-expected, 'independent source pullback vs formula')
        if n < k-1:
            require(S.denom(S.cancel(pulled)).has(z) is False,
                    'every earlier moment is polynomial in z')
            F = primitive(S.cancel(pulled), z)
            zero(S.diff(F,z)-pulled, 'earlier moment exact primitive')
        else:
            rr = residues_mod_h(pulled, h)
            zero(S.rem(S.Poly(rr+I,z), S.Poly(h,z)).as_expr(),
                 'first obstruction residues equal -I at all h roots')
            require(rr != 0, 'first obstruction has a nonzero residue')
    # Remainder witnesses that a rational mate is not a polynomial mate.
    require(S.rem(S.Poly(I,z), S.Poly(h,z)).as_expr() != 0,
            'some vertical pole survives')


# Arbitrary squarefree h, not only binomials. k ranges independently.
for h, k in [(1+z**2,1), (1+z**2,2), (1+z**2,3), (1+z**2,4),
             (1+z**3,1), (1+z**3,2), (1+z**3,3),
             ((z+1)*(z+2),2), ((z+1)*(z+2)*(z+3),3)]:
    family(S.expand(h), k)

# Cyclotomic sharp constant, proved for all a,k in the paper.
for a in range(2,6):
    for k in range(1,7):
        summed = sum((-1)**j*S.binomial(k-1,j)/S.Integer(a*j+1)
                     for j in range(k))
        product = S.prod(S.Rational(a*j,a*j+1) for j in range(1,k))
        zero(summed-product, 'nonzero cyclotomic residue constant')
        require(product != 0, 'residue does not vanish')

# Actual automorphism: positive controls must pass every tested moment.
Ppos = s+t**2
zero(jac(Ppos,t)-1, 'positive automorphism')
for n in range(6):
    W = source_moment(Ppos,n)
    pull = S.expand(W.subs(s,T-t**2)*(-2*t))
    zero(S.diff(primitive(pull,t),t)-pull, 'positive moment exactness')

# Triangular decoder is independently checked by direct Laurent extraction.
for M in range(1,7):
    A = S.Matrix(M,M,lambda n,j: S.binomial(n,j)*c**(n-j) if j<=n else 0)
    zero(A.det()-1, 'decoder determinant')
    coeff = [S.Integer((-1)**j*(j+2)) for j in range(M)]
    principal = sum(coeff[j-1]*p**(-j) for j in range(1,M+1))
    for n in range(M):
        beta = S.expand((c+p)**(n+1)*S.diff(principal,p)/S.Integer(n+1))
        observed = beta.coeff(p,-1)
        zero(observed+sum(A[n,j]*coeff[j] for j in range(M)),
             'Laurent residue vs decoder')

# W16-style first-output entrance for the binomial family in a LINEAR frame.
u, cc = S.symbols('u cc')
for a,k in [(2,1),(2,2),(3,2)]:
    # h=1-z^a has the exact rational root rho=1.
    yy = u**k + u**(k+1)*cc
    ss = u**(-1)-yy
    A = S.expand(ss*(1-(ss**k*yy)**a))
    require(all(term.as_powers_dict().get(u,0)>=0 for term in S.Add.make_args(A)),
            'whole first-output chart is polynomial')
    zero(A.subs(u,0)+a*cc, 'nonconstant boundary restriction')
    d = (k+1)*a+1
    require(2*(k*a+1)>d, 'strict majority root survives ST')

print(f'PASS: {checks} exact identity, primitive, residue, source-adapter and mutation checks')
print('Scope: these finite replays are not proofs of universal A1 or of the general descent theorem.')
print('sha256(check_exact.py):',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
