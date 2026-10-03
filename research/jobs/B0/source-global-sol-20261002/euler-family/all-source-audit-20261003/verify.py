#!/usr/bin/env python3
"""Exact supporting checks, not a verification of JC2 or the universal proof."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from math import factorial
from pathlib import Path
import sympy as sp

x, y, t, z = sp.symbols('x y t z')
counts: Counter[str] = Counter()


def eq(a: sp.Expr, b: sp.Expr, category: str) -> None:
    if sp.cancel(a-b) != 0:
        raise AssertionError(f'{category}: {sp.cancel(a-b)}')
    counts[category] += 1


def yes(test: bool, category: str) -> None:
    if not test:
        raise AssertionError(category)
    counts[category] += 1


def act(v: tuple[sp.Expr, sp.Expr], f: sp.Expr) -> sp.Expr:
    return sp.expand(v[0]*sp.diff(f, x)+v[1]*sp.diff(f, y))


def bracket(v: tuple[sp.Expr, sp.Expr], w: tuple[sp.Expr, sp.Expr]):
    return tuple(sp.expand(act(v, q)-act(w, p)) for p, q in zip(v, w))


def laurent_lead(f: sp.Expr) -> tuple[int, sp.Expr]:
    terms: dict[int, sp.Expr] = {}
    for monomial in sp.Add.make_args(sp.expand(f)):
        power = monomial.as_powers_dict().get(t, sp.S.Zero)
        if power.is_integer is not True:
            raise AssertionError('nonintegral t power in Laurent control')
        power = int(power)
        terms[power] = sp.expand(terms.get(power, 0)+monomial/t**power)
    terms = {k:v for k,v in terms.items() if v != 0}
    if not terms:
        raise AssertionError('zero expression in nonzero pole control')
    k = min(terms)
    return k, terms[k]


def run() -> dict:
    # Genuine plane polynomial automorphisms; their complete inverses are known.
    r, s = sp.symbols('r s')
    for m in range(2, 6):
        P, Q = x+y**m, y+(x+y**m)**2
        inv_y = s-r**2
        inv_x = r-inv_y**m
        J = sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
        eq(J, 1, 'automorphism_jacobian')
        for a, b in ((0,0), (1,-1)):
            U = sp.expand(((P-a)*sp.diff(Q,y)-(Q-b)*sp.diff(P,y))/J)
            V = sp.expand((-(P-a)*sp.diff(Q,x)+(Q-b)*sp.diff(P,x))/J)
            E = (U,V)
            eq(act(E,P), P-a, 'whole_source_identities')
            eq(act(E,Q), Q-b, 'whole_source_identities')
            eq(sp.diff(U,x)+sp.diff(V,y), 2, 'whole_source_identities')
            # Formal-target transport is checked on a finite spanning calibration.
            for i,j in ((0,0),(1,0),(0,1),(2,1),(1,2)):
                value=(P-a)**i*(Q-b)**j
                eq(act(E,value),(i+j)*value,'target_eigenspaces')
        eq(inv_x.subs({r:P,s:Q}, simultaneous=True),x,'inverse_identities')
        eq(inv_y.subs({r:P,s:Q}, simultaneous=True),y,'inverse_identities')
        eq(P.subs({x:inv_x,y:inv_y}, simultaneous=True),r,'inverse_identities')
        eq(Q.subs({x:inv_x,y:inv_y}, simultaneous=True),s,'inverse_identities')

    # Exact tame DVR models, including the omitted UNRAMIFIED e=1 case.
    # E(t)=(1+t^e)/(e*t^(e-1)); tangent coefficient derivations are absent here.
    for e in range(1,6):
        et=(1+t**e)/(e*t**(e-1))
        for alpha in range(1,5):
            f=t**(-alpha)
            coefficient=sp.S.One
            for n in range(0,7):
                power, lead=laurent_lead(f)
                yes(power == -alpha-n*e,'all_order_pole_samples')
                eq(lead,coefficient,'all_order_leading_samples')
                # Consecutive DVR lattice lengths are e, not e-1.
                yes((alpha+(n+1)*e)-(alpha+n*e)==e,'filtration_lengths')
                coefficient *= sp.Rational(-alpha-n*e,e)
                f=sp.expand(et*sp.diff(f,t))

    # The existing rational full-J family is not admitted as a plane Keller pair.
    for n in range(1,5):
        P=1+x**(-n)
        Q=-x**(n+1)*y/n
        eq(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x),1,'rational_J_control')
        yes(sp.denom(sp.cancel(P)) != 1,'dropped_polynomiality_detected')
        U=sp.cancel(P*sp.diff(Q,y)-Q*sp.diff(P,y))
        V=sp.cancel(-P*sp.diff(Q,x)+Q*sp.diff(P,x))
        eq(-U/x**2,(x**(-1)+x**(n-1))/n,'rational_boundary_transport')
        eq(sp.diff(U,x)+sp.diff(V,y),2,'rational_control_divergence')

    # Entire polynomial sl2 action: finite-dimensional Lie algebra is not LF.
    ev=(sp.S.One,sp.S.Zero)
    hv=(-2*x,2*y)
    fv=(-x**2,2*x*y)
    for actual,expected in ((bracket(hv,ev),tuple(2*q for q in ev)),
                            (bracket(hv,fv),tuple(-2*q for q in fv)),
                            (bracket(ev,fv),hv)):
        for q,p in zip(actual,expected):
            eq(q,p,'sl2_relations')
    for v in (ev,hv,fv):
        eq(sp.diff(v[0],x)+sp.diff(v[1],y),0,'sl2_divergence')
    f=x
    for n in range(9):
        eq(f,(-1)**n*factorial(n)*x**(n+1),'sl2_nonfinite_orbit')
        f=act(fv,f)
    yes(bracket(ev,fv) != tuple(-q for q in hv),'wrong_sign_mutation')

    # A module need not equal its rank-one reflexive hull at codimension two.
    gb=sp.groebner([t,z],t,z)
    yes(gb.reduce(sp.S.One)[1] == 1,'codimension_two_not_membership')
    eq(sp.gcd(t,z),1,'codimension_one_gcd_control')

    return {
        'status':'PASS',
        'counts':dict(sorted(counts.items())),
        'supporting_checks':sum(counts.values()),
        'scope':'Finite exact calibrations of identities and controls only; not universal proof certification.',
        'universal_vanishing_obtained':False,
        'independent_review':'NOT RUN',
        'repository_wide_gate':'NOT RUN',
        'github_write':'NOT PERFORMED',
        'sympy':sp.__version__,
    }


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=Path('checks.json'))
    args=p.parse_args()
    result=run()
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(result,sort_keys=True))
