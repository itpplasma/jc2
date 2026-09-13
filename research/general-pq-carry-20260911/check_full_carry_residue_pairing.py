#!/usr/bin/env python3
"""Exact self-audit for the full scalar-window residue pairing.

The accompanying proof is universal. These finite checks are not a proof
of JC2, an independent review, or a claim that local rigidity gives descent.
"""
from __future__ import annotations

from typing import Mapping
from math import gcd

import sympy as sp

t, z, x = sp.symbols('t z x')
Expr = sp.Expr
ASSERTIONS = 0


def equal(a, b, label: str = '') -> None:
    global ASSERTIONS
    if isinstance(a, sp.MatrixBase):
        if a.shape != b.shape or any(sp.cancel(v) != 0 for v in a-b):
            raise AssertionError(label or (a, b))
    elif sp.cancel(a-b) != 0:
        raise AssertionError(label or (a, b))
    ASSERTIONS += 1


def truncated_mul(a: Mapping[int, Expr], b: Mapping[int, Expr], cap: int):
    out: dict[int, Expr] = {}
    for i, ai in a.items():
        for j, bj in b.items():
            if i+j <= cap:
                out[i+j] = out.get(i+j, sp.S.Zero) + ai*bj
    return {i: sp.expand(v) for i, v in out.items() if v != 0}


def power_coeffs(A: Expr, exponent: sp.Rational, low: int) -> dict[int, Expr]:
    """Selected monic A**exponent, retaining exactly t-powers >= low."""
    A = sp.Poly(A, t)
    n = A.degree()
    if A.LC() != 1 or n < 1:
        raise ValueError('A must be monic of positive degree')
    exponent = sp.Rational(exponent)
    top = n*exponent
    if top.q != 1:
        raise ValueError('The selected Laurent t-exponents must be integral')
    top = int(top)
    cap = top-low
    if cap < 0:
        return {}
    small = {n-i[0]: c for i, c in A.terms() if i[0] != n and c != 0}
    acc: dict[int, Expr] = {0: sp.S.One}
    if not small:
        return {top: sp.S.One}
    mindeg = min(small)
    term: dict[int, Expr] = {0: sp.S.One}
    binom = sp.S.One
    for j in range(1, cap//mindeg + 1):
        term = truncated_mul(term, small, cap)
        binom = binom*(exponent-j+1)/j
        if binom == 0:
            break
        for d, v in term.items():
            acc[d] = acc.get(d, sp.S.Zero)+binom*v
    return {top-d: sp.expand(v) for d, v in acc.items()
            if top-d >= low and sp.expand(v) != 0}


def packet(A: Expr, modes: Mapping[sp.Rational, Expr], low: int):
    out: dict[int, Expr] = {}
    for exponent, coefficient in modes.items():
        if coefficient == 0:
            continue
        for degree, v in power_coeffs(A, exponent, low).items():
            out[degree] = out.get(degree, sp.S.Zero)+coefficient*v
    return {d: sp.expand(v) for d, v in out.items() if sp.expand(v) != 0}


def positive_part(coeffs) -> Expr:
    return sp.expand(sum(v*t**d for d, v in coeffs.items() if d >= 0))


def residue(h: Expr, f: Expr) -> Expr:
    """Coefficient [t^-1] h/f, computed by polynomial remainder."""
    F = sp.Poly(f, t)
    rem = sp.Poly(sp.rem(h, f, t), t)
    return sp.cancel(rem.nth(F.degree()-1)/F.LC())


def multiplication(h: Expr, f: Expr):
    a = sp.degree(f, t)
    return sp.Matrix(a, a, lambda i, j: sp.Poly(
        sp.rem(h*t**j, f, t), t).nth(i))


def pairing(f: Expr, g: Expr):
    a = sp.degree(f, t)
    return sp.Matrix(a, a, lambda i, j: residue(g*t**(i+j), f))


def direct_jacobian(A: Expr, modes, n: int):
    """Differentiate the actual finite packet, not its rational proxy."""
    derivative_modes: dict[sp.Rational, Expr] = {}
    for exponent, coefficient in modes.items():
        exponent = sp.Rational(exponent)
        derivative_modes[exponent-1] = coefficient*exponent
    coeffs = packet(A, derivative_modes, -(2*n-3))
    return sp.Matrix(n-1, n-1,
                     lambda i, j: coeffs.get(-(i+1+j), sp.S.Zero))


def sylvester_resultant(f: Expr, g: Expr):
    """Fixed f-first convention, checked directly instead of relying on PRS swaps."""
    F, Q = sp.Poly(f,t), sp.Poly(g,t)
    a, b = F.degree(), Q.degree()
    rows=[]
    for i in range(b):
        rows.append([0]*i+F.all_coeffs()+[0]*(b-1-i))
    for i in range(a):
        rows.append([0]*i+Q.all_coeffs()+[0]*(a-1-i))
    return sp.Matrix(rows).det()


def check_pairing_identity(f: Expr, g: Expr):
    a, b = sp.degree(f, t), sp.degree(g, t)
    lc = sp.Poly(f, t).LC()
    G, H = pairing(f, sp.S.One), pairing(f, g)
    equal(H, G*multiplication(g, f), 'Frobenius factorization')
    equal(G.det(), (-1)**(a*(a-1)//2)/lc**a, 'perfect repeated-root pairing')
    equal(H.det(), (-1)**(a*(a-1)//2)*sylvester_resultant(f, g)/lc**(a+b),
          'Hankel-resultant sign and leading-coefficient power')
    return G, H


def main():
    global ASSERTIONS
    matrix_cases = 0
    for a in range(1, 6):
        f = (a+1)*(t**a + (t if a > 1 else 0) + 2)
        for g in (sp.Integer(3), t+1, t**(a+2)+t+3):
            check_pairing_identity(f, g)
            matrix_cases += 1
        repeated = (a+1)*t**a
        check_pairing_identity(repeated, t+2)
        check_pairing_identity(repeated, t**(a+1))
        matrix_cases += 2

    automorphism_cases = 0
    for n in range(2, 7):
        for k in (1, 2):
            A = t**n+z
            modes = {sp.Integer(k): sp.S.One, sp.Rational(1, n): sp.S.One}
            C = packet(A, modes, -(n-1))
            B = positive_part(C)
            equal(B, A**k+t, 'literal polynomial automorphism')
            for j in range(1, n-1):
                equal(C.get(-j, 0), 0, 'full pre-scalar window')
            equal(C[-(n-1)], z/n, 'scalar sign')
            f, g = sp.diff(A, t), sp.diff(B, t)
            G, H = check_pairing_identity(f, g)
            equal(direct_jacobian(A, modes, n), H, 'actual packet derivative')
            c = sp.expand(sp.diff(A,z)*g-f*sp.diff(B,z))
            equal(c, 1, 'Keller Bezout identity')
            inverse = multiplication(sp.diff(A,z)/c, f)*G.inv()
            equal(H*inverse, sp.eye(n-1), 'constructive inverse')
            flow = sp.Matrix([sp.diff(sp.Poly(A,t).nth(j),z) for j in range(n-1)])
            rhs = sp.zeros(n-1,1); rhs[n-2] = c/n
            equal(H*flow, rhs, 'unique scalar source direction')
            equal(H[:n-2,:].rank(), n-2, 'pre-scalar rank')
            equal(H.rank(), n-1, 'fixed-scalar rank')
            if n >= 3:
                equal(sp.discriminant(f,t), 0, 'repeated critical points retained')
            automorphism_cases += 1

    # A nondividing 3:5, beta=2, all-active coefficient point. This is
    # NOT asserted to satisfy either source endpoint or plane descent.
    A = sp.expand((t*t+1)**3+t*(t*t+1)+t)
    n = 6
    exponents = [sp.Rational(r,3) for r in (-2,-1,1,2,4,5)]
    cols = [power_coeffs(A,e,-5) for e in exponents]
    C = sp.Matrix(5,6,lambda i,j: cols[j].get(-i-1,0))
    lam = sp.symbols('l0:6')
    solution = sp.linsolve(list(C*sp.Matrix(lam)-sp.Matrix([0,0,0,0,1]))
                          +[lam[-1]-1], lam)
    if solution is sp.EmptySet:
        raise AssertionError('Chosen all-active calibration has no normalized packet')
    weights = next(iter(solution))
    if any(w.free_symbols for w in weights):
        raise AssertionError('Calibration must have exact fixed rational weights')
    modes = dict(zip(exponents, weights))
    coeffs = packet(A,modes,-6)
    B = positive_part(coeffs)
    for j in range(1,5): equal(coeffs.get(-j,0),0)
    equal(coeffs[-5],1)
    f,g = sp.diff(A,t),sp.diff(B,t)
    G,H = check_pairing_identity(f,g)
    equal(direct_jacobian(A,modes,n),H,'3:5 moving-root packet derivative')
    equal(H.rank(),5)
    equal(H[:4,:].rank(),4)
    inverse = multiplication(sp.invert(g,f,t),f)*G.inv()
    equal(H*inverse,sp.eye(5))
    # Full moving-D chart, including all zero/nonzero digit choices:
    d,c11,c10,c01,c00 = sp.symbols('d c11 c10 c01 c00')
    D=t*t+d
    aa=sp.Poly(sp.expand(D**3+(c10+c11*t)*D+c00+c01*t),t)
    change=sp.Matrix([aa.nth(j) for j in range(5)]).jacobian(
        [d,c11,c10,c01,c00])
    equal(abs(change.det()),3,'full root/digit change has constant determinant')
    change0=change.subs({d:1,c11:1,c10:0,c01:1,c00:0})
    equal((H*change0)[:4,:].rank(),4,'D-preblock rank n-beta')
    equal((H*change0).rank(),5,'moving D is not frozen')

    # Exact inhomogeneous Euler identity at the all-active point.
    m = int(sp.degree(B,t)); N=n+m-1
    Eu=sp.Matrix([(n-k)*sp.Poly(A,t).nth(k) for k in range(n-1)])
    S=sp.zeros(n-1,1)
    for exponent,weight in modes.items():
        col=power_coeffs(A,exponent,-(n-1))
        S+=sp.Matrix([(m-n*exponent)*weight*col.get(-j,0)
                      for j in range(1,n)])
    target=sp.zeros(n-1,1); target[n-2]=N*coeffs[-(n-1)]
    equal(H*Eu,target-S,'full multimode Euler-forcing identity')

    arithmetic_cases=0
    for beta in range(2,13):
        for alpha in range(1,beta):
            if gcd(alpha,beta)!=1:
                continue
            Delta=beta-alpha
            for p in range(2,10):
                for q in range(p+1,2*p+5):
                    NN=beta*(p+q)-1
                    ee=NN//gcd(NN,Delta)
                    if not (ee>p+q and gcd(ee,beta)==1):
                        raise AssertionError('source arithmetic bound')
                    if beta*p%ee==0 or beta*q%ee==0:
                        raise AssertionError('one-mode constant coefficient must vanish')
                    arithmetic_cases+=1
    # A homogeneous canonical system can have polynomial solutions when
    # the scalar exponent is not the small residual Delta.
    HA=t*t+z*z; HB=t**3+sp.Rational(3,2)*z*z*t
    equal(sp.diff(HA,z)*sp.diff(HB,t)-sp.diff(HA,t)*sp.diff(HB,z),3*z**3)
    hc=packet(HA,{sp.Rational(3,2):sp.S.One},-1)
    equal(hc[-1],sp.Rational(3,8)*z**4,'classical homogeneous positive control')

    # Off the full pre-scalar locus, the rational proxy must not be used.
    offA=t**4+t+1; offm={sp.Rational(3,2):sp.S.One}
    offC=packet(offA,offm,-3); offB=positive_part(offC)
    offH=pairing(sp.diff(offA,t),sp.diff(offB,t))
    if direct_jacobian(offA,offm,4)==offH:
        raise AssertionError('Off-locus calibration failed to detect the missing premise')
    ASSERTIONS += 1

    print('full scalar-window residue pairing: exact self-audit passed')
    print(f'general polynomial/repeated-root/common-root pairs: {matrix_cases}')
    print(f'literal automorphism packets: {automorphism_cases}')
    print('nondividing all-active calibration: p=3,q=5,beta=2')
    print('all-active Magnus weights:', tuple(weights))
    print('all-active determinant:', H.det())
    print(f'single-mode source arithmetic cases: {arithmetic_cases}')
    print('multimode Euler forcing and homogeneous positive control: passed')
    print(f'exact assertions: {ASSERTIONS}')
    print('No global branch exclusion, independent review, or JC2 proof claimed.')


if __name__ == '__main__':
    main()
