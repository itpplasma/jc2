#!/usr/bin/env python3
"""Exact controls for an attempted unrestricted diagonal/residue closure.

These checks verify displayed polynomial identities and countercontrols.
They do not verify JC2, an all-degree vanishing theorem, or source existence.
Requires Python >=3.10 and SymPy. No network or external execution.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import sympy as sp

x, y, u, v = sp.symbols('x y u v')
COUNTS: Counter[str] = Counter()


def equal(a, b, category: str) -> None:
    residual = sp.cancel(a - b)
    if residual != 0:
        raise AssertionError(f'{category}: {residual}')
    COUNTS[category] += 1


def require(value: bool, category: str) -> None:
    if not bool(value):
        raise AssertionError(category)
    COUNTS[category] += 1


def second(f):
    return f.subs({x: u, y: v}, simultaneous=True)


def jacobian(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x))


def divided_data(P, Q):
    rows = []
    for f in (P, Q):
        mixed = f.subs(x, u)
        rows.append([sp.cancel((f-mixed)/(x-u)),
                     sp.cancel((mixed-second(f))/(y-v))])
    matrix = sp.Matrix(rows)
    B = sp.expand(matrix.det())
    return matrix, B, sp.expand(P-second(P)), sp.expand(Q-second(Q))


def certificate(P, Q, kap):
    mat, B, f, g = divided_data(P, Q)
    p1, p2, q1, q2 = list(mat)
    equal(p1*(x-u)+p2*(y-v), f, 'difference_identities')
    equal(q1*(x-u)+q2*(y-v), g, 'difference_identities')
    equal(B*(x-u), q2*f-p2*g, 'adjugate_certificates')
    equal(B*(y-v), -q1*f+p1*g, 'adjugate_certificates')
    equal(B.subs({u:x, v:y}, simultaneous=True), kap, 'diagonal_value')
    C = sp.cancel((B-B.subs(u,x))/(x-u))
    D = sp.cancel((B.subs(u,x)-kap)/(y-v))
    require(sp.denom(C) == 1 and sp.denom(D) == 1, 'polynomial_certificate')
    equal(B-kap, (x-u)*C+(y-v)*D, 'diagonal_ideal')
    Acoef = sp.expand(C*q2-D*q1)
    Bcoef = sp.expand(-C*p2+D*p1)
    equal(B*(B-kap), Acoef*f+Bcoef*g, 'global_idempotent_certificate')
    return B, C, D, f, g


def run() -> dict:
    COUNTS.clear()
    maps = [(x, y), (2*x+3*y, x+2*y)]
    for m in range(2,5):
        maps += [(x+y**m, y), (x, y+x**m)]
    for m, k in ((2,2), (2,3), (3,2)):
        P=x+y**m
        maps.append((P, y+P**k))
    nonconstant = 0
    for P, Q in maps:
        kap=jacobian(P,Q)
        require(kap != 0 and not kap.free_symbols, 'actual_Keller_controls')
        B, C, D, f, g = certificate(P,Q,kap)
        if B.free_symbols:
            nonconstant += 1
    require(nonconstant > 0, 'raw_Bezoutian_constancy_is_too_strong')

    for m, k in ((2,2),(2,3),(3,2)):
        P=x+y**m
        Q=y+P**k
        B,C,D,f,g=certificate(P,Q,sp.S.One)
        P2=second(P)
        H=sum(P**(k-1-j)*P2**j for j in range(k))
        L=sum(y**(m-1-j)*v**j for j in range(m))
        a1=1+L*H; a2=-L
        b1=-H; b2=sp.S.One
        equal(x-u,a1*f+a2*g,'automorphism_membership')
        equal(y-v,b1*f+b2*g,'automorphism_membership')
        equal(B-1,(C*a1+D*b1)*f+(C*a2+D*b2)*g,'automorphism_membership')

    cyclic=[]
    for n in range(2,8):
        P=x**n
        Q=y/(sp.Integer(n)*x**(n-1))
        equal(jacobian(P,Q),sp.S.One,'punctured_source_full_J')
        require(sp.denom(sp.cancel(Q)) != 1,'punctured_source_not_plane')
        _, B, _, _=divided_data(P,Q)
        Epoly=(1+sum(x**j*u**(n-j) for j in range(1,n)))/sp.Integer(n)
        gb=sp.groebner([x**n-1,u**n-1],x,u,domain=sp.QQ)
        rational_difference=sp.together(B-Epoly)
        numerator=sp.fraction(rational_difference)[0]
        equal(gb.reduce(sp.expand(numerator))[1],0,'cyclic_projector_reduction')
        equal(gb.reduce(sp.expand(Epoly**2-Epoly))[1],0,'cyclic_projector_idempotent')
        require(gb.reduce(sp.expand(1-Epoly))[1] != 0,'cyclic_projector_not_one')
        require(gb.reduce(sp.expand(Epoly))[1] != 0,'cyclic_projector_not_zero')
        equal(sp.rem(Epoly.subs(u,x)-1,x**n-1,x),0,'cyclic_diagonal_local_value')
        cyclic.append({'degree':n,'idempotent_nontrivial':True})

    finite_fields=[]
    for prime in (2,3,5,7):
        P=x-x**prime
        Q=y
        kap=sp.Poly(jacobian(P,Q),x,modulus=prime)
        require(kap == sp.Poly(1,x,modulus=prime),'positive_characteristic_J')
        require(jacobian(P,Q) != 1,'same_formula_not_char_zero_Keller')
        _,B,_,_=divided_data(P,Q)
        normal=sp.Poly(B-(1-(x-u)**(prime-1)),x,u,modulus=prime)
        require(normal.is_zero,'positive_characteristic_projector_formula')
        for a in range(prime):
            for b in range(prime):
                value=int(B.subs({x:a,u:b})) % prime
                require(value == int(a==b),'positive_characteristic_all_sheets')
        finite_fields.append({'characteristic':prime,'fibre_size':prime})

    for m in range(2,13):
        P=x+y**m; Q=y
        U=sp.expand(P*sp.diff(Q,y)-Q*sp.diff(P,y))
        V=sp.expand(-P*sp.diff(Q,x)+Q*sp.diff(P,x))
        equal(U,x+(1-m)*y**m,'radial_residue_control')
        equal(V,y,'radial_residue_control')
        equal(jacobian(U,V),1,'radial_residue_control')
        require(sp.Poly(U,x,y).total_degree()+sp.Poly(V,x,y).total_degree()-2>0,'Euler_Jacobi_degree_without_infinity_premise')
        equal(((1-m)*y**m).subs(y,0),0,'common_infinity_root_retained')
        equal(V.subs(y,0),0,'common_infinity_root_retained')

    for k in range(1,41):
        c=sp.Rational(sp.binomial(2*k,k), (k+1)*16**k)
        require(c>0,'algebraic_inverse_nonzero_tail')
        require(c<=sp.Rational(1,4**k),'exponential_decay_not_exact_vanishing')

    return {
        'status':'PASS',
        'counts':dict(sorted(COUNTS.items())),
        'supporting_checks':sum(COUNTS.values()),
        'actual_polynomial_automorphism_controls':len(maps),
        'nonconstant_raw_Bezoutian_automorphisms':nonconstant,
        'punctured_plane_controls':cyclic,
        'positive_characteristic_controls':finite_fields,
        'universal_idempotent_equals_one_proved':False,
        'global_boundary_vanishing_proved':False,
        'independent_mathematical_review':'NOT RUN',
        'repository_wide_gate':'NOT RUN',
        'scope':'Exact identities and finite countercontrols; no universal JC2 exclusion or inverse.',
        'python':sys.version.split()[0],
        'sympy':sp.__version__,
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('checks.json'))
    args=parser.parse_args()
    report=run()
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(report,sort_keys=True))
