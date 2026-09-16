#!/usr/bin/env python3
"""Exact eigenfunction-descent falsifier and four-inverse assembly controls."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import platform
import sympy as sp

COUNTS: dict[str, int] = {}


def check(section: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(section)
    COUNTS[section] = COUNTS.get(section, 0) + 1


def zero(section: str, expression: sp.Expr) -> None:
    check(section, sp.cancel(expression) == 0)


def main() -> None:
    x,y,U,V,z,t = sp.symbols('x y U V z t')
    h=z**2+1
    k=z**3+sp.Rational(3,2)*z
    X=h/t**2
    Y=k/t**3
    zero('terminal_angular_identity',3*sp.diff(h,z)*k-2*h*sp.diff(k,z)+3)
    zero('auxiliary_euler',-t*sp.diff(X,t)-2*X)
    zero('auxiliary_euler',-t*sp.diff(Y,t)-3*Y)
    zero('auxiliary_eigenfunction',-t*sp.diff(t,t)+t)
    elimination=4*(x**3-y**2)*t**6-3*x*t**2-1
    zero('elimination_polynomial',elimination.subs({x:X,y:Y}))
    zero('reconstruct_z',Y*t**3/(X*t**2+sp.Rational(1,2))-z)
    # Independent elimination via resultant, with no assertion of degree-six minimality.
    resultant=sp.resultant(x*t**2-h, y*t**3-k,z)
    zero('resultant_oracle',4*resultant-elimination)
    gap=sp.expand(h**3-k**2)
    zero('same_fibre_gap',gap-(sp.Rational(3,4)*z**2+1))
    check('same_fibre_simple_roots',sp.gcd(sp.Poly(gap,z),sp.Poly(sp.diff(gap,z),z)).degree()==0)
    check('same_fibre_units',sp.gcd(sp.Poly(gap,z),sp.Poly(h*k,z)).degree()==0)
    for r in range(1,13):
        numerator,denominator=sp.fraction((k/h)**r)
        check('radial_pole_order',sp.degree(numerator,z)-sp.degree(denominator,z)==r)
        check('finite_fibre_unit',sp.gcd(sp.Poly(gap,z),sp.Poly(numerator*denominator,z)).degree()==0)
    # The map x=h/t^2, y=k/t^3 is dominant, hence injective on C(x,y).
    zero('chart_dominance',sp.diff(X,z)*sp.diff(Y,t)-sp.diff(X,t)*sp.diff(Y,z)-3/t**6)

    # All four inverse identities, including nonunit numerical Jacobians.
    for n in range(1,6):
        for degree in range(1,4):
            for c in (sp.Rational(2),sp.Rational(-3,2)):
                P=x+y**n
                Q=c*y+P**degree
                B=(V-U**degree)/c
                A=U-B**n
                jac=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
                zero('jacobian_guard',jac-c)
                zero('inverse_left_x',A.subs({U:P,V:Q},simultaneous=True)-x)
                zero('inverse_left_y',B.subs({U:P,V:Q},simultaneous=True)-y)
                zero('inverse_right_P',P.subs({x:A,y:B},simultaneous=True)-U)
                zero('inverse_right_Q',Q.subs({x:A,y:B},simultaneous=True)-V)
                # Coprime target linear forms have coprime pullbacks for this Keller pair.
                check('coprime_pullback',sp.Poly(sp.gcd(P-1,Q-2),x,y).total_degree()==0)
    P=x+y**3
    Q=2*y+P**2
    G=sp.groebner([U-P,V-Q],x,y,U,V,order='lex',domain=sp.QQ)
    B=(V-U**2)/2
    A=U-B**3
    zero('groebner_assembly',G.reduce(x-A)[1])
    zero('groebner_assembly',G.reduce(y-B)[1])
    check('groebner_assembly',len(G.polys)==2)
    # Dropping the Keller condition invalidates the denominator-cancellation lemma.
    Pbad=x
    Qbad=x*y
    check('nonkeller_denominator_control',sp.gcd(Pbad,Qbad)==x)
    zero('nonkeller_denominator_control',Qbad/Pbad-y)
    check('nonkeller_denominator_control',sp.diff(Pbad,x)*sp.diff(Qbad,y)-sp.diff(Pbad,y)*sp.diff(Qbad,x)==x)
    path=Path(__file__)
    print(json.dumps({'status':'PASS','assertions':sum(COUNTS.values()),'by_section':COUNTS,
        'python':platform.python_version(),'sympy':sp.__version__,
        'script_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'scope':'exact controls only; no original-field eigenfunction or universal degree-one producer'},indent=2,sort_keys=True))

if __name__=='__main__':
    main()
