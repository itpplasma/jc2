#!/usr/bin/env python3
"""Validate exact two-variable QQ candidates, with separate failure reasons.
Input: JSON list; each component is {numerator: terms, denominator: terms}.
A term is [nonnegative x exponent, nonnegative y exponent, rational string].
Only direct rational collision certificates are accepted here. Algebraic-number
coefficients require a separate field-aware validator, not float substitution.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any
import sympy as s

x, y = s.symbols('x y')

def rat(value: Any) -> s.Rational:
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError('Coefficients and points must be exact rational strings or integers')
    q = Fraction(value)
    return s.Rational(q.numerator, q.denominator)

def poly(terms: list) -> s.Expr:
    out = s.Integer(0)
    for term in terms:
        if len(term) != 3:
            raise ValueError('A sparse term must be [i,j,coefficient]')
        i,j,c = term
        if any(type(e) is not int or e < 0 for e in [i,j]):
            raise ValueError('Polynomial exponents must be nonnegative integers')
        out += rat(c)*x**i*y**j
    return s.expand(out)

def read_rational(record: dict) -> s.Expr:
    num, den = poly(record['numerator']), poly(record['denominator'])
    if den == 0:
        raise ValueError('Zero denominator')
    return s.cancel(num/den)

def validate(record: dict) -> dict:
    if record.get('field') != 'Q' or len(record['components']) != 2:
        raise ValueError('This validator supports exactly two components over Q')
    funcs = [read_rational(c) for c in record['components']]
    fracs = [s.fraction(f) for f in funcs]
    native = all(not den.free_symbols for _,den in fracs)
    jac = s.cancel(s.det(s.Matrix(funcs).jacobian([x,y])))
    keller = not jac.free_symbols and jac != 0
    points = [tuple(map(rat,p)) for p in record.get('points',[])]
    if any(len(p) != 2 for p in points):
        raise ValueError('Each point needs two coordinates')
    constraints = [poly(c['terms']) for c in record.get('nonzero',[])]
    defined = []
    images = []
    for pt in points:
        sub = dict(zip([x,y],pt))
        good = all(s.expand(den.subs(sub)) != 0 for _,den in fracs)
        good = good and all(s.expand(g.subs(sub)) != 0 for g in constraints)
        defined.append(bool(good))
        images.append(tuple(s.cancel(f.subs(sub)) for f in funcs) if good else None)
    collision = len(set(points)) >= 2 and all(defined) and len(set(images)) == 1
    reasons = []
    if not native: reasons.append('NOT_NATIVE_POLYNOMIAL')
    if not keller: reasons.append('JACOBIAN_NOT_NONZERO_CONSTANT')
    if not collision: reasons.append('NO_DEFINED_DISTINCT_COLLISION_CERTIFICATE')
    return {'name':record['name'],'native_polynomial':native,'jacobian':str(jac),
            'constant_nonzero_jacobian':bool(keller),'points_defined':defined,
            'images':[[str(a) for a in hit] if hit is not None else None for hit in images],
            'collision_certified':collision,
            'terminal_counterexample_certified':bool(native and keller and collision),
            'failure_reasons':reasons,
            'degree_certificate_checked':False}

def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python validate_candidate.py candidates.json')
    records = json.loads(Path(sys.argv[1]).read_text())
    results = [validate(r) for r in records]
    for record,result in zip(records,results):
        for key,expected in record.get('expected',{}).items():
            if result[key] != expected:
                raise AssertionError((record['name'],key,expected,result[key]))
    print(json.dumps({'status':'PASS','sympy':s.__version__,'results':results},indent=2))

if __name__ == '__main__':
    main()
