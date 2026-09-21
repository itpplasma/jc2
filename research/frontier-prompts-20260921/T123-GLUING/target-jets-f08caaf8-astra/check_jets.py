#!/usr/bin/env python3
"""Exact algebra for J18; finite checks do not prove source applicability."""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from math import factorial, gcd
from pathlib import Path
import sympy as sp


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, default=Path('jet-checks.json'))
    ns = ap.parse_args()
    a, b, c = sp.symbols('a b c')
    rows = []

    def check(name, condition):
        ok = bool(condition)
        rows.append({'name': name, 'pass': ok})
        if not ok:
            raise AssertionError(name)

    def equal(name, left, right=0):
        check(name, sp.cancel(left-right) == 0)

    def power_coefficient(j, k):
        z = -sp.Rational(j, 4)
        ans = 0
        for nc in range(k//3+1):
            for nb in range((k-3*nc)//2+1):
                na = k-3*nc-2*nb
                n = na+nb+nc
                ans += (sp.ff(z, n)*a**na*b**nb*c**nc /
                        (factorial(na)*factorial(nb)*factorial(nc)))
        return sp.expand(ans)

    v = {8: 1, 9: 2*a, 10: a*a+2*b, 11: 2*c+2*a*b}
    jets = {j: sp.factor(sum(i*vi*power_coefficient(j, j-i)
            for i, vi in v.items())/j) for j in [13, 14, 15, 17]}
    expected = {
      13: 6*a*a*c+3*a*b*b-2*b*c,
      14: -(54*a**3*c+27*a*a*b*b-50*a*b*c-12*b**3+4*c*c)/4,
      15: sp.Rational(19,32)*(46*a**4*c+23*a**3*b*b-74*a*a*b*c
              -24*a*b**3+16*a*c*c+16*b*b*c),
      17: sp.Rational(7,2048)*(28710*a**6*c+14355*a**5*b*b
          -88450*a**4*b*c-34800*a**3*b**3+34400*a**3*c*c
          +74400*a*a*b*b*c+14400*a*b**4-24576*a*b*c*c
          -9600*b**3*c+1024*c**3)}
    for j in jets:
        equal(f'coefficient_{j}', jets[j], expected[j])
        equal(f'scaling_{j}', jets[j], a**(j-8)*jets[j].subs(
            {a: 1, b: b/a**2, c: c/a**3}, simultaneous=True))
    equal('b_3_forbidden', jets[13].subs({a: 1, b: 3}), 27)
    subc = 3*b*b/(2*(b-3))
    equal('c_elimination', jets[13].subs({a: 1, c: subc}), 0)
    equal('eliminated_15', jets[15].subs({a: 1, c: subc}),
          19*b**3*(5*b+12)/(8*(b-3)**2))
    equal('zero_b_14', jets[14].subs({a: 1, b: 0, c: 0}), 0)
    special = {a: 1, b: -sp.Rational(12,5), c: -sp.Rational(8,5)}
    for j, value in [(13,0),(14,-sp.Rational(1664,125)),
                     (15,0),(17,-sp.Rational(616,25))]:
        equal(f'special_{j}', jets[j].subs(special), value)
    equal('a_zero_13', jets[13].subs(a,0), -2*b*c)
    equal('a_b_zero_17', jets[17].subs({a:0,b:0}), sp.Rational(7,2)*c**3)
    equal('even_13', jets[13].subs({a:0,c:0}), 0)
    equal('even_15', jets[15].subs({a:0,c:0}), 0)
    equal('even_17', jets[17].subs({a:0,c:0}), 0)
    # (5,13): after legal shears v=t^12+3*a*t^13.
    for j, value in [(14,-3*a*a),(15,sp.Rational(19,2)*a**3)]:
        got = (12*power_coefficient(j,j-12)
               +39*a*power_coefficient(j,j-13))/j
        equal(f'rectangle_5_13_{j}', got.subs({b:0,c:0}), value)
    pairs = [(p,18-p) for p in range(4,9) if gcd(p,18-p)==1]
    check('degree_split_exhaustive', pairs == [(5,13),(7,11)])
    # An exact Groebner consistency check is not the universal proof.
    gb = sp.groebner([jets[j].subs(a,1) for j in (13,15,17)],c,b)
    check('groebner_consistency', list(gb) == [c+b*b/2, b**3])
    # Symbolic all-b controls of the failed proposed wider jet theorem.
    B = sp.symbols('B', positive=True, integer=True)
    for j, k, value in [(2*B,2,-1),(3*B-4,3,B/2)]:
        z = -j/4
        got = (8*sp.ff(z,k)/factorial(k)
               +2*(B+4)*sp.ff(z,k-1)/factorial(k-1))/j
        equal(f'all_B_coefficient_level_{k}', got, value)
    for B0 in range(7,40,2):
        check(f'curve_degree_coprime_{B0}', gcd(B0,B0+4)==1)
        check(f'capacity_violation_{B0}', B0*(B0+4)>4*(2*B0+4))
        if B0>=9:
            check(f'delay_mutation_{B0}', 3*B0-4>=2*B0+5)
    # Mutations have explicit failing predicates, not copies of expected PASS.
    check('mutation_wrong_special_17_rejected', jets[17].subs(special) != 0)
    check('mutation_allow_delay_17_rejected', jets[17].subs({a:0,b:0,c:1}) != 0)
    check('mutation_missing_first_pair_coefficient', jets[14].subs({a:1,b:0,c:0}) == 0)
    out = {'status':'PASS_EXACT_ALGEBRA_NOT_SOURCE_REVIEW',
           'python':platform.python_version(),'sympy':sp.__version__,
           'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'checks':rows,'count':len(rows)}
    ns.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(rows)} exact jet and boundary-control assertions.')

if __name__ == '__main__':
    main()
