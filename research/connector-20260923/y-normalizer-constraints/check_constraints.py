#!/usr/bin/env python3
"""Exact checks for the Y-normalizer and corank-one residue packets.

All arithmetic is over QQ. No finite computation certifies the universal
geometric statements. This script tests formulas and explicit countermodels.
Run: python check_constraints.py (requires SymPy).
"""
from __future__ import annotations
from fractions import Fraction
from math import comb, gcd
import sympy as sp


def poly_add(p, q, scale=Fraction(1)):
    ans = dict(p)
    for mon, c in q.items():
        ans[mon] = ans.get(mon, Fraction(0)) + scale*c
        if not ans[mon]:
            del ans[mon]
    return ans


def poly_mul(p, q):
    ans = {}
    for (i,j), a in p.items():
        for (k,l), b in q.items():
            mon = (i+k,j+l)
            ans[mon] = ans.get(mon, Fraction(0)) + a*b
    return {m:c for m,c in ans.items() if c}


def poly_deriv(p, var):
    ans = {}
    for mon, c in p.items():
        degree = mon[var]
        if degree:
            out = list(mon)
            out[var] -= 1
            ans[tuple(out)] = degree*c
    return ans


def jac_dict(p, q):
    return poly_add(poly_mul(poly_deriv(p,0), poly_deriv(q,1)),
                    poly_mul(poly_deriv(p,1), poly_deriv(q,0)), Fraction(-1))


def quotient_length(gens, a, b):
    """Count the standard monomials of a zero-dimensional QQ quotient."""
    gb = sp.groebner(gens, a, b, order="grevlex", domain=sp.QQ)
    assert gb.is_zero_dimensional
    lead = [tuple(p.LM(order=gb.order).exponents) for p in gb.polys]
    ai = min(i for i,j in lead if j == 0)
    bj = min(j for i,j in lead if i == 0)
    return sum(not any(i >= u and j >= v for u,v in lead)
               for i in range(ai) for j in range(bj))


def main():
    u,c,s,t,v,a,b = sp.symbols("u c s t v a b")
    checks = 0

    # The graph-section model on P1 x P1 has two polynomial affine charts.
    for d in range(2,11):
        X = 1/u
        Y = u**(2*d)*c-u**d
        jac = sp.cancel(sp.det(sp.Matrix([[sp.diff(X,u),sp.diff(X,c)],
                                          [sp.diff(Y,u),sp.diff(Y,c)]])))
        assert jac == -u**(2*d-2)
        primitive_du = sp.expand(Y*sp.diff(X,u))  # lambda = Y dX
        assert sp.Poly(primitive_du, u,c).total_degree() >= 0
        assert sp.simplify(-sp.diff(primitive_du,c)+jac) == 0
        assert sp.expand(Y-u**d*(u**d*c-1)) == 0
        checks += 4
    bad_primitive = sp.expand((u**2*c-u)*(-u**-2))
    assert bad_primitive.coeff(u,-1) == 1  # d=1 is not this regular-primitive class.
    checks += 1
    print("PASS graph-section transition, volume, primitive, fibre multiplicities; d=2..10")

    # Rank-one germs, including nonconstant units and higher terms of h.
    for e in range(2,7):
        for k in range(2,7):
            h = t**k+2*t**(k+1)
            integrand = sp.Poly((s-(v**k+2*v**(k+1)))**(e-1)*(1+s+3*v+2*v**2),v)
            G = sp.integrate(integrand.as_expr(), (v,0,t))
            assert sp.expand(sp.diff(G,t)-(s-h)**(e-1)*(1+s+3*t+2*t**2)) == 0
            # A truncated evaluation suffices here and keeps exact checks small.
            order = k*(e-1)+1
            restricted = sp.Poly(sp.expand(G.subs(s,h)),t)
            terms = restricted.terms()
            lowest = min(mon[0] for mon, coeff in terms if coeff)
            expected = sum(Fraction((-1)**j*comb(e-1,j),k*j+1) for j in range(e))
            assert lowest == order
            assert restricted.coeff_monomial(t**order) == sp.Rational(expected.numerator,expected.denominator)
            assert expected > 0 and gcd(k,order) == 1
            local = sp.Poly(G.subs(s,0),t)
            assert min(mon[0] for mon,coeff in local.terms() if coeff) == order
            checks += 5
    print("PASS corank-one local orders, nonconstant unit, and primitive image parameter; e,k=2..6")

    # Removing the unique-ramification-branch hypothesis really breaks the assertion.
    for r in range(2,7):
        G = t**(2*r)+s*t**r
        assert sp.factor(sp.diff(G,t)) == r*t**(r-1)*(s+2*t**r)
        assert sp.expand(G.subs(s,-2*t**r)) == -t**(2*r)
        assert gcd(r,2*r) == r
        checks += 3
    print("PASS negative control: a second critical component allows ramified residue at rank one")

    # Arbitrarily large residue degrees on an actual smooth finite model.
    for r in range(2,9):
        ell = 2*r-1
        q = {(j,ell*(r-j)):Fraction((-1)**(r-j)*comb(r,j),ell*(r-j)-j)
             for j in range(r+1)}
        p = {(1,1):Fraction(1)}
        expected_jac = {(j,ell*(r-j)):Fraction((-1)**(r-j)*comb(r,j))
                        for j in range(r+1)}
        assert jac_dict(p,q) == expected_jac  # no CAS used for this Jacobian check
        Q = sum(sp.Rational(cc.numerator,cc.denominator)*a**i*b**j
                for (i,j),cc in q.items())
        P = a*b
        assert sp.expand(sp.diff(P,a)*sp.diff(Q,b)-sp.diff(P,b)*sp.diff(Q,a)-(a-b**ell)**r) == 0
        C = sum(q.values(),Fraction(0))
        assert C != 0
        assert sp.expand(Q.subs(a,b**ell)-sp.Rational(C.numerator,C.denominator)*b**(r*ell)) == 0
        assert gcd(ell+1,r*ell) == r
        assert quotient_length([P,Q],a,b) == 2*r*r
        assert 2*r*r-(r+1)*r == r*(r-1)
        checks += 7
    print("PASS corank-two finite models: f=r, e=r+1, local degree=2r^2; r=2..8")
    print(f"PASS: {checks} exact assertions (QQ); no claim of independent mathematical review")

if __name__ == "__main__":
    main()
