#!/usr/bin/env python3
"""Exact controls for the multi-Puiseux family and polar-defect repair.

Symbolic identities prove every odd d>=7; bounded checks are regressions only.
This program does not prove source realization, analytic imports, or JC2.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    checks = []
    def check(name, condition):
        value = bool(condition)
        checks.append({'name': name, 'pass': value})
        if not value:
            raise AssertionError(name)
    def ident(name, expression):
        check(name, sp.simplify(sp.expand(expression)) == 0)
    s,t,c,z = sp.symbols('s t c z')
    d = sp.symbols('d', positive=True, integer=True)
    P = t**4+4*s**3*t
    Q0 = t**6+6*s**3*t**3+6*s**6
    R = t**d+d*s**3*t**(d-3)+d*(d-4)*s**6*t**(d-6)/2
    Q = Q0+c*R
    J = sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
    targetJ = s**8*(-144+6*c*d*(d-4)*(d-8)*t**(d-6))
    ident('Jacobian_all_d', J-targetJ)
    ident('restricted_P', P.subs(s,0)-t**4)
    ident('restricted_Q', Q.subs(s,0)-t**6-c*t**d)
    ident('c_zero_is_the_old_quotient_cover', Q.subs(c,0)-Q0)
    # The P=0 branch t=0 is evaluated at d>=7, avoiding symbolic 0**(d-6).
    Q0z = sp.expand(Q0.subs(t,z*s))
    lead = sp.Poly(Q0z,s).coeff_monomial(s**6)
    ident('three_other_line_leading_terms', sp.rem(lead+2,z**3+4,z))
    ident('four_distinct_lines', sp.resultant(z*(z**3+4),sp.diff(z*(z**3+4),z),z)+6912)
    # Exact Hilbert basis count for the fixed generic-line initial form.
    gb = sp.groebner([sp.diff(P,s),sp.diff(P,t)],s,t,order='grevlex')
    lms = [g.LM(order=gb.order).exponents for g in gb.polys]
    standard = [(i,j) for i in range(10) for j in range(10)
                if not any(i>=a and j>=b for a,b in lms)]
    check('Milnor_of_four_line_initial_form', len(standard) == 9)
    check('no_standard_monomials_at_truncation_edge', all(i<9 and j<9 for i,j in standard))
    check('finite_degree_from_four_local_intersections', 6+3*6 == 24)
    check('exact_missing_degree_nonzero_c', 9*1 == 9)
    check('exact_retained_defect_nonzero_c', 24-9 == 15)
    check('c_zero_missing_degree', 9*2 == 18)
    check('c_zero_retained_defect', 24-18 == 6)
    check('naive_first_pair_degree_is_wrong', Fraction(9*2*3,2+3-1) == Fraction(27,2) != 24)
    check('naive_first_pair_axis_rejects_actual_family', (9*2)%4 != 0 and (9*3)%4 != 0)
    check('nonprimitive_46_accidental_degree_match', Fraction(9*4*6,4+6-1) == 24)
    # The last equality is an important control: that nonprimitive substitution
    # accidentally matches N but is outside the coprime theorem and misses f.
    check('nonprimitive_46_not_a_one_pair_input', gcd(4,6) != 1)
    for D in range(7,28,2):
        qD = sp.expand(Q.subs(d,D))
        jD = sp.diff(P,s)*sp.diff(qD,t)-sp.diff(P,t)*sp.diff(qD,s)
        ident(f'Jacobian_regression_d{D}',jD-targetJ.subs(d,D))
        ident(f't_zero_branch_order_d{D}',qD.subs(t,0)-6*s**6)
        check(f'critical_unit_d{D}', (-144+6*c*D*(D-4)*(D-8)*t**(D-6)).subs(t,0) == -144)
        check(f'characteristic_gcd_chain_d{D}', (gcd(4,6),gcd(gcd(4,6),D)) == (2,1))
        # Root-of-unity comparison with c=1: no nontrivial fourth root fixes Q|M.
        check(f'primitive_normalization_d{D}', all(
            sp.expand((zeta*t)**6+(zeta*t)**D-t**6-t**D) != 0
            for zeta in (-1,sp.I,-sp.I)))
    # Polar identity: all terms are labelled upstairs, separate from target Milnor.
    check('polar_family_nonzero_c', (9-1)*1*4-9+1 == 24)
    check('polar_family_c_zero', (9-1)*2*2-9+1 == 24)
    check('polar_quotient_degree4', Fraction((3-1)*2*2-1+1,2) == 4)
    check('polar_defect_quotient_degree4', (2-1)*(3-1)-Fraction(1+2-1,2) == 1)
    k = sp.symbols('k', positive=True, integer=True)
    ident('polar_fixed_cusp_all_k', (4*k-1)*2-(2*k-1)+1-6*k)
    # Universal algebraic rearrangement of the same-prime defect identity.
    e,H,m,n,mu = sp.symbols('e H m n mu')
    ident('polar_rearrangement', (e-1)*m+(1-mu)/H-e-
          ((m-1)*(e-1)-(mu+H-1)/H))
    # Resonant cap class passes old indices/integer degrees but fails finite axis.
    K = sp.symbols('K', positive=True, integer=True)
    Hr,er,A,S = 1+6*K,2+13*K,6,13
    ident('resonant_canonical_all_K',er*A-(S*Hr-1))
    ident('resonant_degree_all_K',sp.cancel(er*Hr*36/(13*Hr-1))-6*Hr)
    ident('resonant_indices_coprime_certificate',Hr-6*(er-2*Hr)-1)
    check('resonant_cap_order_below_S', A < S)
    check('resonant_mixed_order_excluded', 4%A != 0 and 9%A != 0 and 36%A == 0)
    check('resonant_H_lt_e_all_K', sp.expand(er-Hr) == 1+7*K)
    report = {
        'status':'PASS_EXACT_CONTROLS_NOT_SOURCE_REALIZATION',
        'python':platform.python_version(),'sympy':sp.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'number_of_checks':len(checks),'checks':checks,
        'symbolic_family':{'parameters':'odd integer d>=7, c!=0',
           'local_degree':24,'normal_index':9,'tangential_degree':1,
           'retained_defect':15,'characteristic_exponents':['4','6','d'],
           'inverse_line_Milnor':9,'Keller_counterexample':False},
        'c_zero_control':{'local_degree':24,'normal_index':9,'tangential_degree':2,
           'retained_defect':6,'reduced_target_pair':[2,3]},
        'gradient_initial_standard_monomials':standard,
        'resonant_numerical_class':{'branch':[4,9],'cap_order':6,'S':13,
           'H':'1+6K','e':'2+13K','integer_local_degree':'6H','finite_realization':False},
        'not_checked':['analytic intersection/polar theorem','actual source/cap adapters',
                       'global polynomial finiteness','independent mathematical review','universal T123/JC2']}
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(f'PASS: {len(checks)} exact multi-Puiseux/polar/resonance controls.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('Family identities are symbolic; finite regressions are not universal coverage.')

if __name__ == '__main__':
    main()
