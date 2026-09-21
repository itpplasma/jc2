#!/usr/bin/env python3
"""Exact finite-axis arithmetic and mutation controls; not analytic proof review."""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path
import platform
import sympy as sp


def validate(a: int, b: int, e: int, f: int) -> None:
    if not all(type(v) is int for v in (a, b, e, f)):
        raise ValueError('Integer parameters required')
    if not (2 <= a < b and gcd(a, b) == 1 and e >= 2 and f >= 1):
        raise ValueError('Invalid finite singular-branch parameters')


def axis_test(a: int, b: int, e: int, f: int) -> tuple[bool, bool]:
    validate(a, b, e, f)
    C = f*(a+b)-1
    return (e*a % C == 0, e*b % C == 0)


def divisors(n: int) -> list[int]:
    if n <= 0:
        raise ValueError('Zero resonance has no finite divisor exhaustion')
    ds = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted(set(ds + [n//d for d in ds]))


def monomials(ws: int, wt: int, degree: int) -> list[tuple[int, int]]:
    return [(i, (degree-ws*i)//wt) for i in range(degree//ws+1)
            if (degree-ws*i) % wt == 0]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    checks: list[dict] = []

    def check(name: str, value: bool) -> None:
        passed = bool(value)
        checks.append({'name': name, 'pass': passed})
        if not passed:
            raise AssertionError(name)

    expected = {(2,3): [], (2,5): [1], (2,7): [], (3,4): [1],
                (2,9): [], (3,5): [], (2,11): []}
    table = []
    for (a,b), hs_expected in expected.items():
        constants = [abs(a*(10-a-b)), abs(b*(10-a-b))]
        hs = sorted({(d+1)//(a+b) for c in constants for d in divisors(c)
                     if (d+1) % (a+b) == 0})
        check(f'AX_divisor_exhaustion_{a}_{b}', hs == hs_expected)
        table.append({'branch': [a,b], 'constants': constants, 'possible_H': hs})
    check('no_nonempty_tail_in_table', all(all(h == 1 for h in r['possible_H']) for r in table))
    # Finite-loop cross-check only. The equality of predicates is proved in text.
    count = 0
    for a in range(2,7):
        for b in range(a+1,12):
            if gcd(a,b) != 1:
                continue
            for f in range(1,6):
                for e in range(2,25):
                    C = f*(a+b)-1
                    g = gcd(C,e)
                    ws, wt = C//g, e//g
                    integer_weights = (a*f*wt % ws == 0, b*f*wt % ws == 0)
                    if axis_test(a,b,e,f) != integer_weights:
                        raise AssertionError('Primitive-weight equivalence')
                    count += 1
    check('primitive_weight_equivalence_regressions', count > 0)

    check('degree4_quotient_OR_not_AND', axis_test(2,3,3,2) == (False, True))
    check('smooth_A4_OR_not_AND', axis_test(2,5,3,1) == (True, False))
    check('smooth_E6_pass', any(axis_test(3,4,3,1)))
    check('degree12_quotient_pass', any(axis_test(2,3,9,2)))
    check('omit_quotient_order_detected', not any(axis_test(2,3,3,1)))
    check('E8_integral_local_degree_passes', Fraction(19*2*3*5,15) == 38)
    check('E8_canonical_equation_passes', 19 == 10*2-1)
    check('E8_axis_necessary_condition_fails', axis_test(3,5,19,2) == (False,False))
    check('E8_first_monomial_certificate', monomials(15,19,114) == [(0,6)])
    check('E8_second_monomial_certificate', monomials(15,19,190) == [(0,10)])

    s,t = sp.symbols('s t')
    k = sp.symbols('k', integer=True, positive=True)
    P = t**2+s**(2*k)
    Q = t**3+sp.Rational(3,2)*s**(2*k)*t
    J = sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
    check('fixed_cusp_J_all_k', sp.simplify(J-3*k*s**(4*k-1)) == 0)
    check('fixed_cusp_FA_first_all_k', sp.simplify((4*k*2)/4-2*k) == 0)
    check('fixed_cusp_FA_second_all_k', sp.simplify((4*k*3)/4-3*k) == 0)
    check('fixed_cusp_unbounded_defect_preserved', sp.simplify(4*k*6/4-4*k-2*k) == 0)
    # Distinguish the old upload's wrong branch from the legitimate E8 row.
    check('E8_delta_four', (3-1)*(5-1)//2 == 4)
    check('local_37_delta_six_exceeds_intrinsic_budget', (3-1)*(7-1)//2 > 5)
    try:
        divisors(abs(3*(10-3-7)))
    except ValueError:
        check('resonance_not_finitely_enumerated', True)
    else:
        check('resonance_not_finitely_enumerated', False)
    # This is a step-specific control, not a germ satisfying all hypotheses.
    check('nonfinite_weighted_pair_vanishes_on_axis', (t**6).subs(t,0) == 0 and (t**10).subs(t,0) == 0)
    check('nonfinite_pair_J_zero', sp.diff(t**6,s)*sp.diff(t**10,t)-sp.diff(t**6,t)*sp.diff(t**10,s) == 0)

    # Verify the same-prime elimination as a polynomial identity, not a guessed sign.
    H,S,a,b = sp.symbols('H S a b', integer=True)
    C = H*(a+b)-1
    check('same_prime_divisor_identity', sp.expand((a+b)*(S*H-1)-S*C-(S-a-b)) == 0)
    # Independent exact solutions of the unbounded empty-tail cap equation.
    solutions = []
    attempts = 0
    for tau in (5,6,7,8):
        for z in (0,1):
            for A in range(2-z):
                for B in (0,1):
                    c9 = Fraction(32-(10*tau-42)*z-14*A-18*B,30*tau-168)
                    attempts += 1
                    if c9.denominator == 1 and c9 >= 0 and c9+z >= 1:
                        solutions.append([tau,z,A,B,int(c9)])
    check('empty_tail_unbounded_equation_no_solution', solutions == [])
    # The weak Euler/planarity profile remains, and is rejected ONLY on actual finiteness.
    check('weak_609_Euler_survives', 609-304-304 == 1)
    check('weak_609_planarity_survives', 203+87+321-609 == 2)
    check('weak_609_local_realization_fails', not any(axis_test(3,5,19,2)))
    for params in [(2,4,3,1),(1,3,3,1),(2,3,1,1),(2,3,3,0),(2,3,3,True)]:
        try:
            axis_test(*params)
        except ValueError:
            check(f'invalid_input_rejected_{params}', True)
        else:
            check(f'invalid_input_rejected_{params}', False)

    report = {'status':'PASS_EXACT_CONTROLS_NOT_ANALYTIC_REVIEW',
              'python':platform.python_version(), 'sympy':sp.__version__,
              'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'checks':checks, 'number_of_checks':len(checks),
              'primitive_weight_regression_rows':count, 'AX_table':table,
              'empty_tail_linear_attempts':attempts, 'empty_tail_solutions':solutions,
              'E8_monomials':{'114':[[0,6]],'190':[[0,10]]},
              'not_checked':['circle-action extension and linearization',
                 'actual finite source to paired cyclic uniformization',
                 'same-prime cap/collar identification', 'analytic branch classification',
                 'independent proof review', 'universal T123 or JC2']}
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(f'PASS: {len(checks)} named exact controls; {count} primitive-weight regression rows.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('No analytic/source-applicability or independent review is certified.')


if __name__ == '__main__':
    main()
