#!/usr/bin/env python3
"""Construct exact canonical branches and test the finite source-degree bound.

Uses the full scalar-window pairing, not a fixed-D Jacobian. No sampled
initial state is claimed to exhaust a family or solve unrestricted JC2.
"""
from __future__ import annotations

from fractions import Fraction as F
from typing import Mapping
import sympy as sp
from check_full_carry_residue_pairing import (
    t, x, packet, power_coeffs, positive_part, direct_jacobian, pairing,
)


def frac(value) -> F:
    value = sp.Rational(value)
    return F(int(value.p), int(value.q))


def mul2(a, b, hcap: int, ucap: int):
    out = {}
    for (i,j), v in a.items():
        for (k,l), w in b.items():
            if i+k <= hcap and j+l <= ucap:
                key = (i+k,j+l)
                out[key] = out.get(key,F(0))+v*w
    return {key:v for key,v in out.items() if v}


def mode_at_order(jets, exponent: F, ell: int):
    """All n-1 negative coefficients of A**exponent at h**ell."""
    n = len(jets)+1
    topf=n*exponent
    if topf.denominator != 1:
        raise ValueError('nonintegral Laurent exponents')
    top=int(topf); cap=top+n-1
    if cap < 0:
        return {}
    E={(j,n-k): v for k,row in enumerate(jets)
       for j,v in enumerate(row) if j<=ell and v}
    term={(0,0):F(1)}; total={(0,0):F(1)}; choose=F(1)
    for s in range(1,cap//2+1):
        term=mul2(term,E,ell,cap)
        choose=choose*(exponent-s+1)/s
        if not choose:
            break
        for key,v in term.items():
            total[key]=total.get(key,F(0))+choose*v
    return {(h,j):total.get((h,top+j),F(0))
            for h in range(ell+1) for j in range(1,n)}


def shifted_coeff(poly, order: int) -> list[F]:
    h=sp.Symbol('h')
    pp=sp.Poly(sp.expand(poly.subs(x,1+h)),h)
    return [frac(pp.nth(i)) for i in range(order+1)]


def reconstruct(A0, modes: Mapping[sp.Rational, sp.Expr], target,
                order: int, stop_on_degree_violation: bool = False):
    """Formal solution around x=1; returns exact Taylor coefficients and witness.

    A coefficient of t**k in a total-degree-n polynomial has x-degree <= n-k.
    Every jet is computed on the unrestricted formal branch before testing it.
    """
    n=sp.degree(A0,t)
    if sp.Poly(A0,t).LC()!=1 or sp.Poly(A0,t).nth(n-1)!=0:
        raise ValueError('monic depressed initial A required')
    modes0={e:sp.sympify(c).subs(x,1) for e,c in modes.items()}
    cc=packet(A0,modes0,-(n-1))
    target0=[sp.sympify(v).subs(x,1) for v in target]
    if any(cc.get(-j,0)!=target0[j-1] for j in range(1,n)):
        raise ValueError('initial point does not satisfy canonical equations')
    if any(target0[j] for j in range(n-2)):
        raise ValueError('full pre-scalar shape required')
    B0=positive_part(cc)
    H=pairing(sp.diff(A0,t),sp.diff(B0,t))
    if H!=direct_jacobian(A0,modes0,n) or H.det()==0:
        raise ValueError('initial fibre is not on the regular canonical locus')
    Hi=[[frac(v) for v in row] for row in H.inv().tolist()]
    jets=[[frac(sp.Poly(A0,t).nth(k))]+[F(0)]*order for k in range(n-1)]
    mt={sp.Rational(e):shifted_coeff(sp.sympify(c),order) for e,c in modes.items()}
    tt=[shifted_coeff(sp.sympify(v),order) for v in target]
    witness=None
    for ell in range(1,order+1):
        residual=[-row[ell] for row in tt]
        for e,coeff in mt.items():
            values=mode_at_order(jets,frac(e),ell)
            for j in range(1,n):
                residual[j-1]+=sum(coeff[s]*values.get((ell-s,j),F(0))
                                   for s in range(ell+1))
        correction=[-sum(Hi[i][j]*residual[j] for j in range(n-1))
                    for i in range(n-1)]
        for k,v in enumerate(correction):
            jets[k][ell]=v
            if v and ell>n-k and witness is None:
                witness=(k,ell,v)
        if witness is not None and stop_on_degree_violation:
            return jets,witness
    return jets,witness


def reconstructed_polynomial(jets):
    n=len(jets)+1
    return sp.expand(t**n+sum(
        sp.Rational(v.numerator,v.denominator)*(x-1)**j*t**k
        for k,row in enumerate(jets) for j,v in enumerate(row) if v))


def require_equal(a,b,label):
    if sp.expand(a-b)!=0:
        raise AssertionError(label)


def main():
    # Genuine polynomial Keller controls in generic monic coordinates.
    # They are not asserted to lie in the residual signed-strip class.
    positives=0
    for n in (2,3,4):
        modes={sp.Rational(1,n):sp.S.One}
        target=[sp.S.Zero]*(n-2)+[x/n]
        jets,witness=reconstruct(t**n+1,modes,target,order=n)
        if witness is not None:
            raise AssertionError('polynomial control was rejected')
        require_equal(reconstructed_polynomial(jets),t**n+x,'exact polynomial reconstruction')
        A=t**n+x; B=t
        require_equal(sp.diff(A,x)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,x),
                      1,'constant Jacobian of polynomial control')
        positives+=1
    B=t*t+x
    A=sp.expand(B*B+t)
    require_equal(sp.diff(A,x)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,x),
                  -1,'constant Jacobian of moving polynomial control')
    modes={sp.Rational(1,2):sp.S.One,
           sp.Rational(-1,4):-sp.Rational(1,2)}
    control_packet=packet(A,modes,-3)
    require_equal(positive_part(control_packet),B,'moving control polynomial part')
    for j,wanted in enumerate((0,0,-x/4),start=1):
        require_equal(control_packet.get(-j,0),wanted,'moving control scalar window')
    jets,witness=reconstruct(A.subs(x,1),modes,[0,0,-x/4],order=4)
    if witness is not None:
        raise AssertionError('moving polynomial control was rejected')
    require_equal(reconstructed_polynomial(jets),A,'nonlinear source reconstruction')
    positives+=1

    # Full signed-strip weights, nondividing p:q, all active coefficients.
    # Initial canonical point only; no endpoint/source completion is assumed.
    alpha,beta,p,q=1,2,3,5
    Delta=beta-alpha; n=beta*p; m=beta*q; L=n+m-1
    A0=sp.expand((t*t+1)**3+t*(t*t+1)+t)
    exponents=[sp.Rational(r,p) for r in (-2,-1,1,2,4,5)]
    columns=[power_coeffs(A0,e,-(n-1)) for e in exponents]
    C=sp.Matrix(n-1,len(exponents),lambda i,j:columns[j].get(-i-1,0))
    lam=sp.symbols('a0:6')
    eta=sp.Rational(1,p*Delta)
    sol=sp.linsolve(list(C*sp.Matrix(lam)-sp.Matrix([0,0,0,0,eta]))
                   +[lam[-1]-1],lam)
    weights=next(iter(sol))
    if any(v.free_symbols for v in weights):
        raise AssertionError('calibration not uniquely rational')
    modes={e:a*x**((q-int(e*p))*Delta) for e,a in zip(exponents,weights)}
    target=[0]*(n-2)+[eta*x**((p+q)*Delta)]
    jets,witness=reconstruct(A0,modes,target,L,stop_on_degree_violation=True)
    if witness is None:
        raise AssertionError('calibration did not expose its predicted degree escape')
    k,j,value=witness
    if j<=n-k or value==0:
        raise AssertionError('invalid degree witness')
    # Independent finite-packet substitution checks every constructed order.
    # Avoid a large bivariate expansion: the coefficient routine above is
    # independent of the fixed-matrix linear solve and rechecks the residual.
    for ell in range(j+1):
        for row in range(1,n):
            total=F(0)
            for e,coefficient in modes.items():
                values=mode_at_order(jets,frac(e),ell)
                mc=shifted_coeff(coefficient,ell)
                total+=sum(mc[s]*values.get((ell-s,row),F(0)) for s in range(ell+1))
            wanted=shifted_coeff(sp.sympify(target[row-1]),ell)[ell]
            if total!=wanted:
                raise AssertionError('reconstructed jet failed exact canonical replay')

    print('initial-fibre reconstruction: exact self-audit passed')
    print(f'polynomial positive controls reconstructed: {positives}')
    print('nondividing source-weighted initial packet: p=3,q=5,beta=2,alpha=1')
    print('Magnus weights:',tuple(weights))
    print(f'proved complete decision cutoff for this tuple: L={L}')
    print(f'early support witness: coefficient t^{k}, Taylor order {j}, allowed degree {n-k}')
    print('exact forbidden Taylor coefficient:',value)
    print(f'canonical equations replayed independently through Taylor order {j}')
    print('The initial packet is excluded; no universal tuple exclusion or JC2 proof claimed.')


if __name__=='__main__':
    main()
