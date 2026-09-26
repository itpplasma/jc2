#!/usr/bin/env python3
"""Exact checks for the complete-pencil ledger dependency; no JC2 certification."""
from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path
import sympy as sp


def run() -> dict:
    checks: list[str] = []

    def check(name: str, condition: object) -> None:
        if not bool(condition):
            raise AssertionError(name)
        checks.append(name)

    def equal(name: str, left: sp.Expr, right: sp.Expr) -> None:
        check(name, sp.cancel(sp.expand(left - right)) == 0)

    def order(expr: sp.Expr, variable: sp.Symbol) -> int:
        numerator, denominator = sp.fraction(sp.cancel(expr))
        if numerator == 0:
            raise ValueError('The zero germ has no finite order')
        def polynomial_order(poly: sp.Expr) -> int:
            return min(power[0] for power, coeff in sp.Poly(poly, variable).terms() if coeff != 0)
        return polynomial_order(numerator) - polynomial_order(denominator)

    D, m, H, B, mu, w, G, b = sp.symbols('D m H B mu w G b')
    e_degree = D - m
    e_local = H - (D-3)*m + B - mu - w
    e_adj = H - D*(D-3) + 2*G - 2*b
    e_rh = B - mu - w - 2*G + 2*b
    equal('universal-polynomial-dependency', e_local, e_adj + (D-3)*e_degree + e_rh)
    equal('local-and-degree-imply-adjunction-minus-RH',
          e_adj.subs(H, D*(D-3)-B+mu+w), -e_rh)
    equal('direct-Riemann-Hurwitz', 2*G-2*b+2*mu-B-(mu-w), -e_rh)

    t, v, z, a, c = sp.symbols('t v z a c')
    for mp, np in [(2,3), (2,5), (3,4), (3,5), (4,7)]:
        check(f'primitive-cusp-{mp}-{np}', gcd(mp,np) == 1)
        equation = z**mp - v**np
        dv = sp.diff(t**mp,t)
        polar = sp.diff(equation,z).subs({v:t**mp,z:t**np}, simultaneous=True)
        cp = order(polar,t)-order(dv,t)
        check(f'cusp-conductor-{mp}-{np}', cp == (mp-1)*(np-1))

    for k in (1,2,4,7):
        equation = (z-v**k)*(z-2*v**k)
        conductors = []
        for factor in (1,2):
            polar = sp.diff(equation,z).subs({v:t,z:factor*t**k}, simultaneous=True)
            conductors.append(order(polar,t))
        check(f'two-smooth-branches-conductor-{k}', conductors == [k,k])
        check(f'contact-counted-twice-{k}', sum(conductors) == 2*k)
        check(f'one-copy-contact-mutation-rejected-{k}', sum(conductors) != k)

    equation = (z**2-v**3)*(z-v**2)
    cusp_polar = sp.diff(equation,z).subs({v:t**2,z:t**3}, simultaneous=True)
    smooth_polar = sp.diff(equation,z).subs({v:t,z:t**2}, simultaneous=True)
    cusp_c = order(cusp_polar,t)-1
    smooth_c = order(smooth_polar,t)
    check('mixed-cusp-whole-conductor', cusp_c == 5)
    check('mixed-smooth-whole-conductor', smooth_c == 3)
    check('mixed-total-conductor', cusp_c+smooth_c == 2*(1+3))
    check('branch-factor-substitution-loses-contact', cusp_c != 2)

    # Actual polynomial automorphisms. In source coordinates (X,Y)=(y,x),
    # the graph fibre is X+Y^d=c and tau=Y.
    for d in (1,2,3,5,8):
        phi = v**(d-1)+z**d-c*v**d
        vv = t**d/(c*t**d-1)
        zz = t**(d-1)/(c*t**d-1)
        equal(f'actual-graph-equation-{d}', phi.subs({v:vv,z:zz}, simultaneous=True), 0)
        polar = sp.diff(phi,z).subs({v:vv,z:zz}, simultaneous=True)
        cp = order(polar,t)-order(sp.diff(vv,t),t)
        check(f'actual-graph-conductor-{d}', cp == (d-1)*(d-2))
        check(f'actual-graph-differential-order-{d}', (d-3)*d-cp == -2)
        equal(f'actual-graph-tau-{d}', zz/vv, 1/t)
        check(f'actual-graph-adjunction-{d}', cp == d*(d-3)+2)

    # Non-Keller map (x,y^d). Its affine branch contribution is essential.
    for d in (2,3,5,11):
        affine_ram = d-1
        check(f'non-Keller-RH-with-affine-term-{d}', -2 == -2*d+affine_ram+(d-1))
        check(f'non-Keller-omitted-affine-term-rejected-{d}', -2 != -2*d+(d-1))
        j_order = -(d-1)
        check(f'non-Keller-local-J-correction-{d}', (1-3)+j_order == -d-1)
        check(f'non-Keller-false-unit-J-rejected-{d}', (1-3) != -d-1)

    # An unbounded symbolic scalar ledger, NOT a source realization.
    n = mu + 1
    degree = 4*n
    mW = 3*n
    cM = degree-4
    cW = (degree-3)*mW+mu+1
    conductor_sum = n*cM+cW
    equal('formal-family-degree', degree, n+mW)
    equal('formal-family-RH-positive-genus', n, mu+1+2-2)
    equal('formal-family-conductor-adjunction', conductor_sum, degree*(degree-3))
    equal('formal-family-local-conductor-sum', conductor_sum, degree*(degree-3)-n+mu+1)
    equal('formal-family-same-prime-contacts', cM, (n-1)*4)
    equal('formal-family-same-prime-cross-budget', degree-4*n, 0)
    equal('formal-family-proposed-upper-bound-fails', degree-(mu+n), 2*mu+3)
    for degree_mu in (11,17,97):
        check(f'formal-family-positive-{degree_mu}',
              all(expr.subs(mu,degree_mu)>0 for expr in (n,degree,mW,cM,cW)))
        check(f'formal-family-pole-floor-{degree_mu}', mW.subs(mu,degree_mu)>=degree_mu+1)
    equal('missing-W-count-mutation', (n-mu-0-2+2), 1)
    equal('cover-lift-overcount-mutation', (3*n-mu-1-2+2), 2*n)
    check('dropped-W-conductor-mutation', sp.expand(conductor_sum-cW-degree*(degree-3)) != 0)

    return {
        'status':'PASS', 'checks_passed':len(checks), 'checks':checks,
        'sympy':sp.__version__, 'coefficient_field':'QQ (symbolic parameters retained)',
        'finite_examples_are_source_counterexamples':False,
        'independent_mathematical_review':False,
        'JC2_or_W16_proved':False,
        'scope':'Universal symbolic syzygy and finite independent local/mutation checks only',
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = run()
    encoded = json.dumps(report,indent=2)+'\n'
    if args.output:
        args.output.write_text(encoded, encoding='utf-8')
    print(json.dumps({key:value for key,value in report.items() if key!='checks'},indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
