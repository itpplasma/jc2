#!/usr/bin/env python3
"""Exact falsifiers for the all-residue U1 valuation normal-form theorem.

These tests corroborate finite identities; they do not prove the universal
statement or close U1.  Only SymPy and the Python standard library are used.
"""
from __future__ import annotations
import json
from dataclasses import dataclass
from functools import reduce
from math import gcd
import sympy as s

x, y, u, c, z = s.symbols('x y u c z')


def terms(expr, variable):
    """Collect a finite Laurent polynomial, rejecting noninteger exponents."""
    out = {}
    for term in s.Add.make_args(s.expand(expr)):
        exponent = term.as_powers_dict().get(variable, s.S.Zero)
        if not exponent.is_Integer:
            raise ValueError(f'noninteger exponent: {exponent}')
        k = int(exponent)
        out[k] = out.get(k, 0) + term / variable**k
    return {k: s.expand(v) for k, v in out.items() if s.expand(v) != 0}


def leading(expr, variable=u):
    tt = terms(expr, variable)
    if not tt:
        raise ValueError('zero has no leading coefficient')
    k = min(tt)
    return k, tt[k]


def pull(expr, q, phi, n=None):
    yp = phi if n is None else phi + u**n*c
    return s.expand(expr.subs({x: u**(-q), y: yp}, simultaneous=True))


def is_source_polynomial(expr):
    return bool(s.cancel(expr).is_polynomial(x, y))


@dataclass
class Record:
    q: int
    e: int
    phi: s.Expr
    name: str


@dataclass
class NormalForm:
    record: Record
    g: int
    degree: int
    G: s.Expr
    basis: list[s.Expr]
    values: list[int]
    sigma: int
    contact_sum: int
    vandermonde_order: int
    defect: int
    steps: list[dict]


def construct(rec):
    q, n, phi = rec.q, rec.q + rec.e, s.expand(rec.phi)
    support = terms(phi, u)
    assert q >= 1 and rec.e >= 1
    assert all(k < n for k in support)
    g = reduce(gcd, [q] + list(support))
    d = q // g
    # Multiplication by phi in C(x)[t]/(t^d-x^-1), t=u^g.
    mat = s.zeros(d)
    for j in range(d):
        for exponent, coefficient in support.items():
            quotient, remainder = divmod(j + exponent // g, d)
            mat[remainder, j] += coefficient * x**(-quotient)
    G = s.expand(mat.charpoly(y).as_expr())
    assert s.Poly(G, y).degree() == d
    assert s.Poly(G, y).LC() == 1
    assert pull(G, q, phi) == 0
    # Exact contact orders; no floating-point roots of unity.
    contacts = [min(k for k in support if (j*(k//g)) % d)
                for j in range(1, d)]
    contact_sum = sum(contacts)
    assert (d*contact_sum) % 2 == 0
    vandermonde_order = d*contact_sum//2
    B = [y**j for j in range(d)]
    values = [leading(pull(b, q, phi))[0] for b in B]
    initial_sum = sum(values)
    defect = vandermonde_order - initial_sum
    assert defect >= 0
    steps = []
    while True:
        collision = next(((i, j) for j in range(d) for i in range(j)
                          if (values[i]-values[j]) % q == 0), None)
        if collision is None:
            break
        i, j = collision
        vi, ai = leading(pull(B[i], q, phi))
        vj, aj = leading(pull(B[j], q, phi))
        m = (vi-vj)//q
        B[j] = s.expand(B[j] - (aj/ai)*x**m*B[i])
        new_value, _ = leading(pull(B[j], q, phi))
        assert new_value > vj
        values[j] = new_value
        assert s.Poly(B[j], y).degree() == j
        assert s.Poly(B[j], y).LC() == 1
        assert sum(values) <= vandermonde_order
        steps.append({'i':i, 'j':j, 'x_power':m,
                      'old_value':vj, 'new_value':new_value})
        assert len(steps) <= defect
    assert len({v % q for v in values}) == d
    assert sum(values) == vandermonde_order
    sigma = n + contact_sum
    gp = pull(G, q, phi, n)
    gv, gl = leading(gp)
    assert gv == sigma and s.Poly(gl, c).degree() == 1
    assert gl.subs(c, 0) == 0
    for b, val in zip(B, values):
        assert leading(pull(b, q, phi, n)) == leading(pull(b, q, phi))
        assert val == leading(pull(b, q, phi))[0]
    return NormalForm(rec,g,d,G,B,values,sigma,contact_sum,
                      vandermonde_order,defect,steps)


def normal_coordinates(F, nf):
    """Exact finite G-division, then triangular monic basis conversion."""
    d, B, G = nf.degree, nf.basis, nf.G
    powers = []
    remaining = s.Poly(F, y, domain=s.QQ.frac_field(x))
    gpoly = s.Poly(G, y, domain=s.QQ.frac_field(x))
    while not remaining.is_zero:
        quotient, rem = remaining.div(gpoly)
        powers.append(rem.as_expr())
        remaining = quotient
    coords = {}
    for k, rem in enumerate(powers):
        rem = s.expand(rem)
        for j in reversed(range(d)):
            coeff = s.Poly(rem, y).coeff_monomial(y**j)
            coeff = s.expand(s.cancel(coeff))
            if coeff != 0:
                for a, scalar in terms(coeff, x).items():
                    assert not scalar.has(x, y)
                    coords[(a,j,k)] = scalar
                rem = s.expand(rem - coeff*B[j])
        assert rem == 0
    reconstructed = s.expand(sum(v*x**a*B[j]*G**k
                                 for (a,j,k),v in coords.items()))
    assert s.expand(F-reconstructed) == 0
    return coords


def check_formula(F, nf):
    coordinates = normal_coordinates(F, nf)
    if not coordinates:
        return
    predicted = min(-nf.record.q*a+nf.values[j]+nf.sigma*k
                    for (a,j,k) in coordinates)
    observed = leading(pull(F, nf.record.q, nf.record.phi,
                            nf.record.q+nf.record.e))[0]
    assert observed == predicted, (nf.record.name,F,predicted,observed)


def bracket(a,b):
    return s.expand(s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x))


def main():
    records = [
        Record(1,2,-u**2,'selected-q1'),
        Record(2,1,-u,'pure-beta-q2'),
        Record(4,2,-u**(-6)-u**(-5)+2*u,'composite-two-characteristics'),
        Record(6,2,-u**(-4)+u**(-3)+u,'composite-leading-gcd-two'),
        Record(6,3,-u**(-4)+2*u**2,'nonprimitive-g-two'),
        Record(4,20,u**(-6)+u**(-5),'polynomial-key-contraction'),
        Record(3,2,u**2,'positive-monomial'),
        Record(4,2,0,'zero-beta'),
        Record(3,7,u**6+u**7,'negative-x-basis-operations'),
    ]
    summaries=[]
    for rec in records:
        nf=construct(rec)
        # Arbitrary-degree formulas are proved on paper, not by this list.
        controls=[1,x,y,x*y+y**2,x**2*y+y**3-2,
                  x**(-1),nf.G,nf.G**2+x**(-2)*nf.basis[-1],
                  x*nf.G**2+nf.basis[-1]*nf.G+x**(-1)]
        for F in controls:
            check_formula(s.expand(F),nf)
        # Deliberately tied chart orders with distinct c degrees.
        h=gcd(rec.q,nf.sigma)
        exponent=rec.q//h
        xpower=nf.sigma//h
        tied=1+x**xpower*nf.G**exponent
        # For the larger degree examples inspect the leading coefficient
        # directly, without expanding a huge complete polynomial.
        eta=leading(pull(nf.G,rec.q,rec.phi,rec.q+rec.e))[1]/c
        assert s.expand(1+eta**exponent*c**exponent) != 0
        if nf.degree <= 2:
            check_formula(s.expand(tied),nf)
        # Finite multiplication/Poisson interface is an exact ring identity.
        Z=nf.G
        F=x+y*Z+Z**2
        H=y+x*Z
        # Full chain rule, not treating Z as a constant source coordinate.
        Ft=x+y*z+z**2; Ht=y+x*z
        px=s.diff(Ft,x)+s.diff(nf.G,x)*s.diff(Ft,z)
        py=s.diff(Ft,y)+s.diff(nf.G,y)*s.diff(Ft,z)
        qx=s.diff(Ht,x)+s.diff(nf.G,x)*s.diff(Ht,z)
        qy=s.diff(Ht,y)+s.diff(nf.G,y)*s.diff(Ht,z)
        assert s.expand((px*qy-py*qx).subs(z,nf.G)-bracket(F,H)) == 0
        summaries.append({'name':rec.name,'q':rec.q,'e':rec.e,'g':nf.g,
                          'D':nf.degree,'basis_values':nf.values,
                          'sigma':nf.sigma,'initial_defect':nf.defect,
                          'steps':len(nf.steps),'G':str(nf.G),
                          'basis':[str(b) for b in nf.basis]})
    # Source-end controls: forgetting or imposing termwise polynomiality fails.
    nf=construct(records[0])
    assert nf.G == y+x**(-2)
    assert normal_coordinates(y,nf) == {(0,0,1):1,(-2,0,0):-1}
    assert is_source_polynomial(y)
    assert not is_source_polynomial(nf.G)
    assert not is_source_polynomial(x**(-2))
    assert leading(pull(x**(-1),1,-u**2,3))[0] >= 0
    assert not is_source_polynomial(x**(-1))
    # Dropping distinct residue values gives a false no-cancellation claim.
    phi=u**(-6)+u**(-5)
    assert leading(pull(y**2,4,phi))[0] == leading(pull(x**3,4,phi))[0]
    assert leading(pull(y**2-x**3,4,phi))[0] > -12
    # Dropping the source c perturbation makes the norm evaluate to zero.
    assert pull(nf.G,1,-u**2) == 0
    # Without n>max(support phi), perturbation stability is false.
    assert leading(pull(y,2,u**5))[0] == 5
    assert leading(pull(y,2,u**5,3))[0] == 3
    # Full chart determinant retains the actual ramification exponent.
    for rec in records:
        X=u**(-rec.q); Y=rec.phi+u**(rec.q+rec.e)*c
        actual=s.expand(s.diff(X,u)*s.diff(Y,c)-s.diff(X,c)*s.diff(Y,u))
        assert actual == -rec.q*u**(rec.e-1)
    print(json.dumps({'status':'PASS','sympy':s.__version__,
                      'scope':'Exact finite falsifiers; no independent review or U1 closure',
                      'records':summaries},indent=2))

if __name__=='__main__':
    main()
