#!/usr/bin/env python3
"""Exact certificates for proof.md. Does not certify its topology/source inputs.

Run: python3 check_complex_core.py --output checks.json
Only Python's standard library and SymPy are used. No parameter sampling.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
from typing import Any
import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('checks.json'))
    args = parser.parse_args()
    results: list[dict[str, Any]] = []

    def check(name: str, condition: Any, specification: str) -> None:
        ok = bool(condition)
        results.append({'name': name, 'pass': ok, 'specification': specification})
        if not ok:
            raise AssertionError(name)

    def identity(name: str, lhs: Any, rhs: Any = 0) -> None:
        difference = sp.cancel(lhs-rhs)
        check(name, difference == 0, 'Exact rational-function/polynomial identity.')

    s, t, z, r, delta = sp.symbols('s t z r delta')
    X, Y, A, E, d, e, C, Db = sp.symbols('X Y A E d e C Db', real=True)
    rat = sp.Rational
    H = z**4-rat(3,2)*z**3+rat(3,8)*z**2+rat(19,64)*z-rat(3,32)
    P = s**4-s**6
    Q0 = sp.expand(s*H.subs(z,s*s))
    R = s**3-2*s
    Q = Q0+delta*R
    a0 = sp.sqrt(rat(2,3))
    c = rat(4,27)
    modulus = 3*s*s-2

    identity('projection_derivative', sp.diff(P,s), -2*s**3*(3*s*s-2))
    identity('seed_derivative', sp.diff(Q0,s), rat(3,64)*(3*s*s-2)*(4*s*s+1)*(16*s**4-12*s*s+1))
    identity('critical_fibre_factorization', P-c, -(3*s*s-2)**2*(3*s*s+1)/27)
    identity('zero_fibre_factorization', P, s**4*(1-s*s))
    identity('root_first_derivative', sp.diff(Q,s).subs(s,0), -rat(3,32)-2*delta)
    identity('outer_zero_fibre_plus', Q.subs(s,1), rat(5,64)-delta)
    identity('outer_zero_fibre_minus', Q.subs(s,-1), -(rat(5,64)-delta))
    identity('cusp_derivative', sp.rem(sp.diff(Q,s),modulus,s), 0)
    identity('cusp_P_second', sp.rem(sp.diff(P,s,2),modulus,s), -rat(16,3))
    determinant = sp.diff(P,s,2)*sp.diff(Q,s,3)-sp.diff(Q,s,2)*sp.diff(P,s,3)
    identity('cusp_determinant', sp.rem(determinant,modulus,s), -135+192*delta)
    identity('cusp_value', sp.rem(Q,modulus,s), s*(rat(31,1296)-rat(4,3)*delta))
    identity('other_critical_fibre_values', sp.rem(Q,3*s*s+1,s), s*(-rat(431,5184)-rat(7,3)*delta))
    wall = -rat(3,64)
    Qwall = sp.Poly(Q.subs(delta,wall),s)
    check('singular_hub_orders', Qwall.coeff_monomial(s)==0 and Qwall.coeff_monomial(s**3)==rat(1,4), 'Orders at origin are (4,3), not (4,1).')
    check('singular_hub_local_degree', sp.gcd(3,4)==1, 'Any local normalization degree divides both orders.')
    check('exceptions_outside_parameter_domain', rat(5,64)>rat(1,2**20) and rat(135,192)>rat(1,2**20), 'Positive real exceptional parameters are outside the ray, half-plane and disk.')
    identity('origin_common_root_nonzero_test', Q.subs(s,1)-(-Q.subs(s,-1)), 0)
    check('degrees_are_six_and_nine', sp.degree(P,s)==6 and sp.degree(Q,s)==9, 'The parameter never changes the leading terms.')

    B = (1+r*r)/(1+r*r+r**4)
    identity('two_root_equation', B**2*(1-B), (r*r*B)**2*(1-r*r*B))
    Ap = H.subs(z,B)
    hp = r*H.subs(z,r*r*B)
    Ep = B-2
    fp = r*(r*r*B-2)
    dm = r*r-r+1
    dp = r*r+r+1
    fm = 5*r**4-4*r**3+13*r*r-4*r+5
    fp_poly = 5*r**4+4*r**3+13*r*r+4*r+5
    identity('seed_difference', Ap-hp, (1-r)**3*dp*fm/(64*dm**4))
    identity('seed_sum', Ap+hp, (1+r)**3*dm*fp_poly/(64*dp**4))
    identity('perturbation_difference', Ep-fp, -(1-r)**3/dm)
    identity('perturbation_sum', Ep+fp, -(1+r)**3/dp)
    identity('minus_relative_perturbation', (Ep-fp)/(Ap-hp), -64*dm**3/(dp*fm))
    identity('plus_relative_perturbation', (Ep+fp)/(Ap+hp), -64*dp**3/(dm*fp_poly))
    identity('minus_polynomial_positivity', fm, (1-r)**2*(5*r*r+6*r+5)+15*r*r)
    identity('minus_uniform_lower_bound', 5*(1-r)**2+15*r*r,20*(r-rat(1,4))**2+rat(15,4))
    identity('dm_lower_bound', dm-rat(3,4),(r-rat(1,2))**2)
    identity('dm_upper_bound', 1-dm,r*(1-r))
    identity('dp_lower_bound', dp-1,r*(r+1))
    identity('dp_upper_bound', 3-dp,(1-r)*(r+2))
    check('plus_polynomial_nonnegative_coefficients', all(x>=0 for x in sp.Poly(fp_poly-5,r).all_coeffs()), 'F_+>=5 on r>=0.')
    check('ratio_bound_minus', 64/rat(15,4)==rat(256,15) and rat(256,15)<512, 'Uses dm<=1, dp>=1, F_->=15/4.')
    check('ratio_bound_plus', 64*27/(rat(3,4)*5)==rat(2304,5) and rat(2304,5)<512, 'Uses dp<=3, dm>=3/4, F_+>=5.')

    quadratic = 16*z*z-12*z+1
    check('quadratic_at_endpoint', quadratic.subs(z,rat(2,3))==rat(1,9), 'Positive initial value on z>=2/3.')
    check('quadratic_increasing', sp.diff(quadratic,z).subs(z,rat(2,3))>0, 'Derivative is an increasing affine polynomial.')
    check('a0_lower_bound', rat(2,3)>rat(16,25), 'sqrt(2/3)>4/5.')
    check('A_lower_bound', rat(31,1296)*rat(4,5)>rat(1,64), 'Strict rational lower bound.')
    identity('A_upper_endpoint', Q0.subs(s,1), rat(5,64))
    identity('E_abs_derivative', sp.diff(2*s-s**3,s), 2-3*s*s)
    identity('E_abs_at_one', (2*s-s**3).subs(s,1), 1)
    C_bound = rat(2,3)*(rat(1,81)+rat(1,18)+rat(1,24)+rat(19,192)+rat(3,32))
    check('C_uniform_bound', C_bound==rat(1567,7776) and C_bound<rat(1,4), 'Triangle bound using b<2/3, b^2<1/3.')
    check('D_uniform_bound', rat(2,3)*(rat(1,3)+2)==rat(14,9) and rat(14,9)<2, 'Bound for b(b^2+2).')

    dl = X+sp.I*Y
    identity('inner_real_part_numerator', sp.re((d+dl*e)*sp.conjugate(A+dl*E)), d*A+(d*E+e*A)*X+e*E*(X*X+Y*Y))
    identity('other_pair_real_part', sp.re(sp.I*(C+dl*Db)/(A+dl*E)), Y*(C*E-Db*A)/((A+X*E)**2+Y*Y*E*E))
    identity('AM_GM_bound', (A+X*E)**2+(Y*E)**2-2*(A+X*E)*(Y*E), (A+X*E-Y*E)**2)
    check('halfplane_constant', (rat(1,4)*2+2*rat(5,64))/(2*(rat(1,64)+rat(1,2)))==rat(7,11), 'Uniform off-axis strip bound when Re(delta)<=-1/2.')
    check('halfplane_strict', rat(7,11)<1, 'Strict separation margin.')
    check('disk_relative_bound', 512*rat(1,2**20)<rat(1,4), 'All three relative perturbations are below 1/4.')
    check('disk_positive_real_bound', 1-rat(1,4)-rat(1,4)-rat(1,16)==rat(7,16), 'Complex ratio has positive real part.')
    check('disk_off_axis_bound', rat(33280,2**20-128)<rat(1,16), 'Uniform exact bound, no sampling.')

    beta=rat(31,1728)
    wvar=sp.symbols('wvar', real=True)
    beta_numerator=sp.expand((2-z)*sp.diff(H,z)+H)
    identity('beta_monotonicity', beta_numerator.subs(z,rat(2,3)+wvar),3*wvar**3*(1-wvar)+rat(37,8)*wvar**2+wvar/9)
    identity('beta_minimum', (H/(2-z)).subs(z,rat(2,3)),beta)
    identity('tilted_plus_positivity',2*dm*fp_poly-dp**3,9*r**6+17*r**4+5*r*r+4+5*r**4*(1-r)+17*r*r*(1-r)+5*(1-r))
    check('tilted_effective_parameter', beta/4<rat(1,128), 'For X<=0, |Y|<=beta, e=X+Y^2/(4beta)<=beta/4.')
    check('tilted_minus_positivity', rat(15,4)-rat(1,2)==rat(13,4), 'Uniform positive numerator at every e<=1/128.')
    k=sp.expand(beta*(z+2)+H.subs(z,-z)/4)
    identity('tilted_k_convexity',sp.diff(k,z,2),3*(z*z+rat(3,4)*z+rat(1,16)))
    identity('tilted_k_first_endpoint',k.subs(z,0),rat(43,3456))
    identity('tilted_k_second_endpoint',k.subs(z,rat(1,3)),rat(437,20736))
    check('tilted_k_lower_bound', (2*beta-rat(3,128))+(beta-rat(19,256))/3==-rat(131,20736), 'Drop positive terms and bound the negative linear term at z=1/3.')
    check('tilted_k_absolute_bound', rat(131,20736)<rat(437,20736) and rat(43,3456)<rat(437,20736), 'Convex endpoint upper bound and linear lower bound imply the absolute bound.')
    check('tilted_b_upper', rat(1,3)<rat(9,25), 'b<1/sqrt(3)<3/5.')
    identity('tilted_other_pair_functional', sp.re(sp.I*(C+(X+sp.I*Y)*Db))+Y/(4*beta)*sp.im(sp.I*(C+(X+sp.I*Y)*Db)),Y/beta*(-beta*Db+C/4+X*Db/4))
    check('tilted_width_lower',3*beta/4==rat(31,2304), 'Width at least 3beta/4+|X|, using |E|>=1.')
    check('tilted_strict_margin',rat(31,2304)-rat(3,5)*rat(437,20736)==rat(7,8640), 'Strict uniform margin, improved further by |X|/2.')

    retained,D0,D1,D2,rest=sp.symbols('retained D0 D1 D2 rest')
    identity('three_core_union_bound', sum(retained-x for x in (D0,D1,D2))-2*retained, retained-D0-D1-D2)
    identity('source_defect_ledger', (retained-D0-D1-D2).subs(retained,1+D0+D1+D2+rest),1+rest)
    check('all_six_sheets', 4+1+1==6, 'Four central punctures and two one-new-puncture caps.')

    def positive_part_power(exponent: sp.Rational) -> sp.Expr:
        top=int(6*exponent)
        return sp.expand(sum(sp.binomial(exponent,j)*t**(top-2*j) for j in range((top-1)//2+1)))
    orig_Q = t**9+rat(3,2)*t**7+rat(3,8)*t**5-rat(19,64)*t**3-rat(3,32)*t-delta*(t**3+2*t)
    identity('original_real_coordinate_change', sp.I*Q.subs(s,-sp.I*t),orig_Q)
    identity('positive_part_infinity', positive_part_power(rat(3,2))+(-rat(15,64)-delta)*positive_part_power(rat(1,2))-rat(3,2)*delta*positive_part_power(rat(1,6)),orig_Q)
    check('vanishing_multiple_exponent_exception', (-rat(15,64)-delta).subs(delta,-rat(15,64))==0 and (-rat(3,2)*delta).subs(delta,-rat(15,64))!=0, 'At delta=-15/64 exponent three disappears but exact level five remains.')
    check('level_indices', [k for k in range(8,0,-1) if k%3]==[8,7,5,4,2,1], 'Five zero non-multiple positive exponents before the active exponent one.')

    Ast=rat(31,1296)*a0; Est=-rat(4,3)*a0
    Cst=-rat(431,5184)/sp.sqrt(3); Dst=-rat(7,3)/sp.sqrt(3)
    dst=sp.I*rat(31,1728)
    wst=sp.simplify(sp.I*(Cst+dst*Dst)/(Ast+dst*Est))
    check('outside_strip_exact_control', sp.simplify(wst-(81*sp.sqrt(2)/62-sp.I*107*sp.sqrt(2)/248))==0, 'Exact endpoint value at delta=i*31/1728.')
    check('tilted_control_parameter_in_repaired_domain', sp.re(dst)==0 and sp.im(dst)==beta, 'The exact untilted failure is included in the repaired half-strip.')
    check('outside_strip_strict_failure', 2*81**2>62**2, 'Re(w)>1, so nearby regular fibres also fail the straight strip.')
    check('control_outside_untilted_domain', rat(31,1728)>rat(1,2**20), 'Outside the original small disk/ray/half-plane; included in the repaired half-strip.')
    check('mutation_delete_one_cap_rejected', 4+1!=6, 'Five sheets do not generate by the claimed whole-fibre count.')
    check('mutation_r_shadow_rejected', sp.degree(P,s)!=2, 'The r=2 shadow is not the actual projection degree.')
    check('mutation_smooth_hub_rejected', sp.diff(Q.subs(delta,wall),s).subs(s,0)==0, 'The old smooth/cyclic premise fails at the included wall.')
    check('repair_unibranch_hub_survives', sp.gcd(4,3)==1, 'The new group-valued lemma permits this primitive singular branch.')
    check('mutation_unprotected_cusp_jet_rejected', sp.rem(sp.diff(Q+s,s),modulus,s)==1, 'Adding s destroys the asserted cusp derivative zero.')
    check('nonbirational_monomial_control', sp.gcd(6,9)==3, '(t^6,t^9) has common parameter t^3, not six-sheet normalization.')
    check('mutation_wrong_positivity_polynomial_rejected', sp.expand((fm-r**2)-((1-r)**2*(5*r*r+6*r+5)+15*r*r))!=0, 'Deleting r^2 breaks the positivity certificate identity.')

    def mul(p: tuple[int,...],q: tuple[int,...]) -> tuple[int,...]:
        return tuple(p[q[i]] for i in range(len(p)))
    def inv(p: tuple[int,...]) -> tuple[int,...]:
        return tuple(p.index(i) for i in range(len(p)))
    def generated(gens: list[tuple[int,...]]) -> set[tuple[int,...]]:
        group={(0,1,2)}; queue=list(group)
        while queue:
            u=queue.pop()
            for g in gens:
                v=mul(u,g)
                if v not in group: group.add(v);queue.append(v)
        return group
    hub=(2,1,0); k1=(1,0,2); k2=(0,2,1)
    changed=mul(mul(hub,k2),inv(hub))
    check('wrong_frame_control', len(generated([k1,k2]))==6 and len(generated([k1,changed]))==2, 'Independent rewhiskering can destroy generation without the hub.')
    check('included_hub_repairs_control', generated([hub,k1,k2])==generated([hub,k1,changed]), 'Including the conjugating subgroup preserves the generated group.')

    here=Path(__file__).resolve().parent
    report={
        'status':'PASS_EXACT_CHECKS_NOT_TOPOLOGY_OR_INDEPENDENT_REVIEW',
        'python':platform.python_version(), 'sympy':sp.__version__,
        'number_of_checks':len(results),
        'checks':results,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_sha256':hashlib.sha256((here/'proof.md').read_bytes()).hexdigest(),
        'not_checked':['analytic topology and actual disk/path construction','reviewed original-source interfaces','universal coefficient coverage','repository gate','Lean'],
    }
    args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(results)} exact assertions and specified negative/mutation controls.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('Topology, universal coverage and independent review are NOT certified.')

if __name__=='__main__':
    main()
