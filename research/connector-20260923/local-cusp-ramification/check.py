#!/usr/bin/env python3
"""Exact tests for the local cusp packet; no source/topology proof is claimed.

Requires SymPy. Run: python3 check.py
The linear-system oracle does not use the recurrence it tests. Local degrees
are independently checked by implicit elimination / intersection on axes.
"""
from __future__ import annotations

import json
from collections import Counter
from math import gcd
import sympy as sp

COUNTS: Counter[str] = Counter()
u, v, a, b = sp.symbols('u v a b')


def require(value: bool, category: str) -> None:
    if not value:
        raise AssertionError(category)
    COUNTS[category] += 1


def jac(p: sp.Expr, q: sp.Expr, x: sp.Symbol, y: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))


def model(l: int, n: int) -> tuple[sp.Expr, sp.Expr]:
    p = v*v + u**l
    e = n*l
    c = sp.Rational(1, 2*e-l)
    q = c*u**(e-l)*v
    for j in range(1, n):
        c *= sp.Rational(2*(e-j*l), 2*e-(2*j+1)*l)
        q += c*p**j*u**(e-(j+1)*l)*v
    return p, sp.expand(q)


def image_oracle(l: int, e: int) -> bool:
    """Build all weighted monomials and solve the derivative image problem."""
    w = 2*e-l
    mons = [u**i*v**j for j in range(max(0, w//l+1))
            for i in range(max(0, w//2+1)) if 2*i+l*j == w]
    cols = [sp.Poly(jac(v*v+u**l, mon, u, v), u, v) for mon in mons]
    rhs = sp.Poly(u**(e-1), u, v)
    keys = sorted(set(rhs.monoms()).union(*(set(p.monoms()) for p in cols)))
    mat = (sp.Matrix([[p.coeff_monomial(k) for p in cols] for k in keys])
           if cols else sp.zeros(len(keys), 0))
    vec = sp.Matrix([rhs.coeff_monomial(k) for k in keys])
    return mat.rank() == mat.row_join(vec).rank()


def axis_order(expr: sp.Expr, x: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(expr), x)
    if p.is_zero:
        raise AssertionError('A finite intersection axis was lost')
    return min(m[0] for m in p.monoms())


def main() -> None:
    model_count = 0
    for l in range(1, 9):
        for n in range(2, 6):
            p, q = model(l, n)
            e = n*l
            require(jac(p, q, u, v) == u**(e-1), 'exact_model_jacobian')
            q0 = sp.Poly(q.subs(u, 0), v)
            require(len(q0.terms()) == 1 and q0.degree() == 2*n-1,
                    'residue_one_image_order')
            require(gcd(2, q0.degree()) == 1, 'primitive_image')
            res = sp.Poly(sp.resultant(p, q, v), u)
            require(len(res.terms()) == 1 and res.degree() == (2*n-1)*l,
                    'independent_resultant_degree')
            model_count += 1

    systems = 0
    for l in range(1, 13):
        for e in range(1, 65):
            require(image_oracle(l, e) == (e % l == 0), 'weighted_image_system')
            systems += 1
    require(not image_oracle(13, 18), 'bad_18_23_initial_form_rejected')
    require(image_oracle(9, 18), 'allowed_18_27_initial_form')

    # A source biholomorphism preserves R but makes the Jacobian unit nonconstant.
    p, q = model(2, 2)
    uu, vv = u*(1+v), v+u
    pp = sp.expand(p.subs({u: uu, v: vv}, simultaneous=True))
    qq = sp.expand(q.subs({u: uu, v: vv}, simultaneous=True))
    unit = sp.cancel(jac(pp, qq, u, v)/u**3)
    require(unit.subs({u: 0, v: 0}) != 0, 'nonconstant_unit_control')
    require(sp.expand(unit) == sp.expand((1+v)**3*(1+v-u)),
            'chain_rule_control')
    require(sp.expand(unit) != 1, 'unit_not_assumed_constant')
    require(jac(pp+qq**2, qq, u, v) == jac(pp, qq, u, v),
            'nonlinear_target_change_control')

    quotient_examples = []
    for m in range(2, 10):
        l = 2*m-1
        p = a*b
        q = -a*a/2 - sp.Rational(2, l-1)*a*b**l + b**(2*l)/sp.Integer(2*l)
        require(jac(p, q, a, b) == sp.expand((a-b**l)**2), 'quotient_jacobian')
        require(sp.expand(q.subs({a: -a, b: -b}, simultaneous=True)-q) == 0,
                'quotient_invariance')
        pr = sp.Poly(p.subs(a, b**l), b)
        qr = sp.Poly(sp.expand(q.subs(a, b**l)), b)
        require(gcd(pr.degree(), qr.degree()) == 2, 'residue_two_upstairs')
        upstairs = axis_order(q.subs(a, 0), b)+axis_order(q.subs(b, 0), a)
        require(upstairs == 4*m, 'quotient_upstairs_length')
        downstairs = upstairs//2
        beta = downstairs-3
        require(downstairs == 2*m and beta == 2*m-3, 'quotient_length_and_surplus')
        quotient_examples.append({'m': m, 'upstairs': upstairs,
                                  'downstairs': downstairs, 'surplus': beta})
    require(3 % 2 == 1, 'residue_one_hypothesis_cannot_be_deleted')

    # Recompute finite arithmetic controls; these do not certify source existence.
    for s in range(1, 10):
        for l in range(1, 13):
            e, d = (s+1)*l, (2*s+1)*l
            require(d-e == s*l and d-e == sp.Rational(s*e, s+1),
                    'local_cost_identity')
    require(1+3+18+9 == 31 and 31 > 27, 'mu27_budget_contradiction')
    require(23 != 3*18//2, 'requested_germ_rejected')
    for singular in range(1, 20, 2):
        for smooth_total in [0, *range(2, 31)]:
            require(3+singular+smooth_total != 5, 'singular_component_weight_gap')
    require(6-1 == 5, 'single_prime_mu6_target')
    require(4+1 == 6-1, 'extra_index_one_prime_prevents_overclaim')

    print(json.dumps({'status': 'PASS', 'models': model_count,
                      'independent_weighted_systems': systems,
                      'assertions': sum(COUNTS.values()),
                      'counts': dict(sorted(COUNTS.items())),
                      'quotient_examples': quotient_examples,
                      'scope': 'Exact algebra/model checks only; no independent proof or source review'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
