#!/usr/bin/env python3
"""Exact calibration for 05-discriminant-regularity-and-full-monodromy.md.

Requires SymPy. This checks fixed resultant identities, not the all-parameter
end-trivialization theorem or a Keller realization. No numerical root tests.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as sp


def main() -> None:
    x, y, t = sp.symbols('x y t')
    examples = [
        ('A2', y**3-3*y-x**2,
         27*(t+x**2-2)*(t+x**2+2), 4, sp.Integer(27)),
        ('E6', x**3-sp.Rational(9,4)*x+y**4+6*(x-sp.Rational(3,2))*y**2,
         4*(-4*t+4*x**3-9*x)*(-4*t+4*x**3-36*x**2+99*x-81)**2,
         9, sp.Integer(256)),
        ('Broughton_degree_drop', y**3+x*y**2+y,
         27*t**2-4*t*x**3+18*t*x-x**2+4, 3, -4*t),
    ]
    records = []
    for name, h, expected, degree, leading in examples:
        hp = sp.Poly(h, y)
        assert hp.LC() == 1, (name, 'not monic')
        r = sp.resultant(h-t, sp.diff(h,y), y)
        assert sp.expand(r-expected) == 0, (name, 'resultant identity')
        rp = sp.Poly(r, x)
        assert rp.degree() == degree and rp.LC() == leading
        generic_degree = rp.degree()
        special_degree = sp.Poly(r.subs(t,0), x).degree()
        if name == 'Broughton_degree_drop':
            assert generic_degree == 3 and special_degree == 2
            assert sp.Poly(r.subs(t,1),x).LC() != 0
            assert leading.subs(t,0) == 0
        else:
            assert not leading.has(t) and leading != 0
            assert generic_degree == special_degree
        records.append({'name': name, 'H': str(h), 'resultant': str(sp.factor(r)),
                        'degree_x_generic': generic_degree,
                        'degree_x_at_t_zero': special_degree,
                        'leading_x_coefficient': str(leading)})
    # Exact primitive polynomial specialization is needed: substituting after
    # retaining a generic rational-function degree would miss this drop.
    assert sp.Poly(examples[-1][2].subs(t,0),x).as_expr() == 4-x**2
    print(json.dumps({'status': 'PASS', 'sympy_version': sp.__version__,
                      'scope': 'three exact algebraic calibrations; no independent review',
                      'examples': records,
                      'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
                     indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
