#!/usr/bin/env python3
"""Exact author controls for the A1 face-time theorem, not independent review.

Requires SymPy. The universal theorem is proved in proof.md; the bounded
replays below verify formulas and guard mutations, not universal coverage.
"""
from __future__ import annotations

import sys
import sympy as sp

x, y, u, Z, T, c = sp.symbols('x y u Z T c')
s, t = sp.symbols('s t')


def zero(expr: sp.Expr, label: str) -> None:
    if sp.cancel(sp.expand(expr)) != 0:
        raise AssertionError(label)


def jac(p: sp.Expr, q: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.diff(p, a)*sp.diff(q, b)-sp.diff(p, b)*sp.diff(q, a)


def face_data(p: sp.Expr, q: int, shift: sp.Expr, eta: sp.Rational):
    """Construct the exact ramified scaling, checking rather than assuming monicity."""
    py = sp.Poly(p, y)
    d = py.degree()
    if sp.simplify(py.LC()) != 1:
        raise ValueError('source polynomial must be monic in y')
    ell = int(sp.denom(eta))
    m = int(ell*eta*d)
    zscale = int(ell*eta)
    shifted = shift.subs(u, u**ell)
    h_expr = sp.expand(u**m * p.subs({x: u**(-ell*q), y: u**(-zscale)*Z-shifted}, simultaneous=True))
    h = sp.Poly(h_expr, u, Z)  # negative powers are an error, not silently discarded
    if sp.Poly(h_expr, Z).LC() != 1:
        raise AssertionError('cleared polynomial is not monic')
    f = sp.Poly(h_expr.subs(u, 0), Z, domain=sp.QQ)
    factors = sp.factor_list(f)[1]
    mult = [int(power) for factor, power in factors]
    admitted = all(sp.Rational(v)*(q+eta) <= eta*d for v in mult)
    return d, f.as_expr(), mult, admitted


def check_balanced_family() -> None:
    for a in range(2, 7):
        p = (s*t)**a-s
        ps, pt = sp.diff(p, s), sp.diff(p, t)
        bez_a = a**(a-1)*s**(a*(a-2))*t**(a*a-a+1)
        bez_b = sum(sp.binomial(a, j)*ps**(j-1) for j in range(1, a+1))
        zero(bez_a*pt-bez_b*ps-1, f'submersion Bezout a={a}')
        ss, tt = Z**a-T, Z/(Z**a-T)
        zero(p.subs({s:ss, t:tt}, simultaneous=True)-T, f'generic fibre a={a}')
        omega = sp.diff(ss, Z)/pt.subs({s:ss, t:tt}, simultaneous=True)
        zero(omega-1/(Z**a-T), f'independent time form a={a}')
        den = sp.Poly(Z**a-T, Z, domain=sp.QQ.frac_field(T))
        assert sp.gcd(den, den.diff()).degree() == 0
        # At every root r of Z^a=T, residue = 1/(a*r^(a-1)) != 0.
        assert den.degree() == a and den.TC() == -T

        # An actual linear source change supplies monicity without changing the source.
        normalized = sp.expand((-1)**a*p.subs({s:x-y, t:y}, simultaneous=True))
        d, f, mult, admitted = face_data(normalized, a, -u**(a-1), sp.Rational(a))
        zero(f-Z**a*(Z-1)**a, f'balanced face a={a}')
        assert d == 2*a and mult == [a, a] and admitted
        n = 2*a-1
        chart_y = u**n*c+u**(a-1)
        pullback = sp.Poly(sp.expand(normalized.subs({x:u**(-a), y:chart_y}, simultaneous=True)), u, c)
        zero(pullback.as_expr().subs(u, 0)-(-1)**a*a*c, f'nonconstant boundary a={a}')
        assert sp.Poly(pullback.as_expr(), c).LC() == u**(n*d)
        zero(jac(u**(-a), chart_y, c, u)-a*u**(a-2), f'chart determinant a={a}')
    print('PASS: balanced family, global submersion Bezout, nonconstant boundary, and independent residue oracle (a=2..6)')


def check_positive_mates_and_mutation() -> None:
    for r in (3, 5, 7):
        p, mate = x+y**r, y
        zero(jac(p, mate, x, y)-1, f'Keller positive control r={r}')
        d, f, mult, admitted = face_data(p, r, u**(-1), sp.Rational(1))
        zero(f-((Z-1)**r+1), f'positive face r={r}')
        assert mult == [1]*len(mult) and not admitted
        # An invalid, weight-independent half-degree rule would falsely exclude this pair.
        wrong_half_rule = all(2*v <= d for v in mult)
        assert wrong_half_rule
    try:
        face_data(x*y**2+y, 1, sp.Integer(0), sp.Rational(1))
    except ValueError:
        pass
    else:
        raise AssertionError('monicity guard not enforced')
    print('PASS: actual polynomial Keller pairs retained; wrong half-bound and nonmonic-source mutations rejected')


def check_existing_controls() -> None:
    g = s**3*t+s
    p, mate = g**2+t, -g**3
    zero(jac(p, mate, s, t)-3*g**2*(3*s**2*t+1), '(8,12) determinant')
    normalized = sp.expand(p.subs({s:x-y, t:y}, simultaneous=True))
    d, f, mult, admitted = face_data(normalized, 1, u**2, sp.Rational(1))
    zero(f-Z**2*(Z-1)**6, '(8,12) face')
    assert d == 8 and sorted(mult) == [2,6] and not admitted

    k = 1+s**2*t
    p = s*k*(3*k-2)
    rational_mate = t/(3*k-2)**2
    zero(jac(p, rational_mate, s, t)-1, 'retained-pole exact rational Jacobian')
    # Direct top-degree specialization instead of inferring root multiplicities from a label.
    top = sp.Poly(sp.expand(p.subs({s:x-y, t:y}, simultaneous=True)), x, y)
    top_expr = sum(co*x**ij[0]*y**ij[1] for ij,co in top.terms() if sum(ij)==7)
    zero(top_expr-3*(x-y)**5*y**2, 'rational control top form')
    assert 2*5 > 7
    print('PASS: (8,12) and exact retained-pole rational controls have oversized roots and remain outside the exclusion')


def check_c3() -> None:
    z = sp.symbols('z')
    h = 1+x*y
    a = h**3*z+y**2*h*(4+3*x*y)
    b = y+3*x*h**2*z+3*x*y**2*(4+3*x*y)
    d = 2*x-3*x**2*y-x**3*z
    det = sp.Matrix([a,b,d]).jacobian([x,y,z]).det(method='domain-ge')
    zero(det+2, 'C3 Jacobian')
    for point in ((0,0,-sp.Rational(1,4)), (1,-sp.Rational(3,2),sp.Rational(13,2)), (-1,sp.Rational(3,2),sp.Rational(13,2))):
        vals = {x:point[0],y:point[1],z:point[2]}
        assert [sp.simplify(e.subs(vals)) for e in (a,b,d)] == [-sp.Rational(1,4),0,0]
    print('PASS: C3 constant Jacobian and three-point collision; no curve-level theorem applied in dimension three')


def main() -> None:
    print(f'Python {sys.version.split()[0]}; SymPy {sp.__version__}')
    check_balanced_family()
    check_positive_mates_and_mutation()
    check_existing_controls()
    check_c3()
    print('PASS: all exact author controls. Not an independent review or proof of unrestricted A1.')


if __name__ == '__main__':
    main()
