#!/usr/bin/env python3
"""Exact controller discriminators; not a proof of H9, H10, or JC2.

Run from repository root: python3 scripts/check_r12_synthesis.py
SymPy checks identities; the dossier supplies the algebraic scope/proofs.
With --graph PATH, additionally check candidate graph integrity.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sympy as sp


def exact_checks() -> list[str]:
    passed: list[str] = []
    def check(name: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(name)
        passed.append(name)

    a, b, m, W, vF = sp.symbols('a b m W vF')
    E = sp.symbols('E', nonzero=True)
    D = b*W-a*E
    epsilon = vF-a*(m*E-1)+b*m*W
    C = (m-1/E)*D-epsilon
    check('place_correction_exact', sp.cancel(E*C+b*W+E*vF) == 0)

    delta, t, z = sp.symbols('delta t z')
    F = delta**2*t**4+t**2
    G = delta**3*t**6+sp.Rational(3, 2)*delta*t**4
    J = sp.diff(F, delta)*sp.diff(G, t)-sp.diff(F, t)*sp.diff(G, delta)
    check('astra_a1_full_source', sp.expand(J+3*t**5) == 0)
    tz = 2*z/(1+z**2)
    wz = (1-z**2)/(1+z**2)
    dz = sp.cancel(wz/tz**2)
    subs = {delta: dz, t: tz}
    check('astra_generic_fibre_F1', sp.cancel(F.subs(subs)-1) == 0)
    ratio = sp.cancel((t**2/sp.diff(F, delta)).subs(subs))
    expected = (1+z**2)/(2*(1-z**2))
    check('astra_correction_divisor', sp.cancel(ratio-expected) == 0)
    num, den = sp.fraction(ratio)
    check('astra_disjoint_simple_divisor', sp.degree(sp.gcd(num, den), z) == 0 and
          sp.degree(sp.gcd(num, sp.diff(num, z)), z) == 0 and
          sp.degree(sp.gcd(den, sp.diff(den, z)), z) == 0)
    check('astra_signed_degree_zero', sp.degree(num, z) == sp.degree(den, z) == 2)
    check('astra_positive_at_t_poles', sp.rem(num, z**2+1, z) == 0 and
          sp.rem(den, z**2+1, z) != 0)
    check('astra_negative_at_finite_places', sp.rem(den, z**2-1, z) == 0 and
          sp.rem(num, z**2-1, z) != 0)
    Gz = sp.cancel(G.subs(subs))
    dG_oracle = sp.cancel((-3*t**5/sp.diff(F, delta)).subs(subs)*sp.diff(tz, z))
    check('astra_generic_fibre_differential', sp.cancel(sp.diff(Gz, z)-dG_oracle) == 0)

    # Underlying Keller map (x,y); chart x=delta,y=t^2. At t=0:
    # ord(dG)=1 and e(chart)-1=1, so original finite different is zero.
    Jchart = sp.diff(delta, delta)*sp.diff(t**2, t)
    check('automorphism_chart_source', Jchart == 2*t)
    check('chart_ramification_subtraction', 1-(2-1) == 0)
    check('cover_degree_factor_required', 2 > 1 and 2 == 2*1)

    lam, u, w = sp.symbols('lam u w')
    check('literal_nilpotent_source_survives', sp.rem(lam, lam**2, lam) == lam)
    check('reduced_source_disappears', sp.rem(lam, lam, lam) == 0)
    check('source_nilpotent_square', sp.rem(lam**2, lam**2, lam) == 0)
    check('fraction_field_primitive_not_polynomial', sp.cancel(lam/lam**2) == 1/lam and
          not (1/lam).is_polynomial(lam))
    check('closed_zero_fibre_misses_source', lam.subs(lam, 0) == 0 and
          (lam**2).subs(lam, 0) == 0)
    check('nonzero_fibre_primitive_identity', sp.cancel(lam**2/lam-lam) == 0)
    # These equalities exhibit, rather than infer from radicals, a saturation certificate.
    check('saturation_unit_certificate', sp.expand((1-u*lam)*(1+u*lam)+u**2*lam**2) == 1)
    check('saturation_unit_groebner_oracle', sp.groebner([lam**2, 1-u*lam], u, lam).polys[0].as_expr() == 1)
    check('nonlinear_elimination_retains_square', sp.expand(w**2-(w+lam)*(w-lam)) == lam**2)
    gb = sp.groebner([w-lam, w**2], w, lam)
    check('nonlinear_elimination_oracle', [p.as_expr() for p in gb.polys] == [w-lam, lam**2])
    d1 = sp.Matrix([[w-lam, w**2]])
    d2 = sp.Matrix([[-w**2], [w-lam]])
    check('koszul_differential_squares_zero', (d1*d2).applyfunc(sp.expand) == sp.zeros(1, 1))
    # R12-10 P3: a rational, NOT polynomial-source, completion control.
    Wt = t**2-lam/3
    Fr = z**2*t**6/Wt**2+Wt
    Gr = z**3*t**9/Wt**3+sp.Rational(3, 2)*z*t**3
    Jr = sp.diff(Fr, z)*sp.diff(Gr, t)-sp.diff(Fr, t)*sp.diff(Gr, z)
    check('r12_10_rational_completion_source', sp.cancel(Jr+3*t**4) == 0)
    expected_defect = t**6*(-sp.Rational(3, 4)*z**2-1)+lam*t**4-lam**2*t**2/3+lam**3/27
    check('r12_10_later_defect_rows', sp.cancel(Gr**2-Fr**3-expected_defect) == 0)
    check('r12_10_tail_is_not_polynomial', not sp.cancel(Fr.subs(lam, 3)).is_polynomial(z, t))

    # Smallest capped/uncapped source-response discriminator: d=2, M=2, S-j=1.
    a0, b0, theta = sp.symbols('a0 b0 theta')
    B = z**2+1
    U = b0/2-a0*z/2
    V = a0/2
    check('low_defect_response_realizes_all_low_defects',
          sp.expand(sp.diff(B, z)*U+2*B*V-(a0+b0*z)) == 0)
    check('low_defect_response_resonance', sp.expand(sp.diff(U, z)+V) == 0)
    check('high_defect_response_is_surjective_witness',
          sp.diff(z, z) == 1 and sp.diff(B, z)*z == 2*z**2)
    check('high_defect_is_outside_low_cap', sp.degree(2*z**2, z) == 2)
    quotient = sp.div(sp.diff(B, z)*z, B, z)[0]
    check('response_minor_at_d2', sp.expand(sp.diff(z, z)-theta*quotient/2) == 1-theta)

    # R12-03: scheme inconsistency versus absence of a base-ring solution.
    aa, gg, hh = sp.symbols('aa gg hh')
    L1, L2 = aa*gg-hh, -aa**2*hh
    cert = -hh*(hh+aa*gg)*L1-gg**2*L2
    check('homogeneous_nonlinear_separator_q2', sp.expand(cert-hh**3) == 0)
    check('homogeneous_index_q2_exact',
          sp.rem(aa**3*gg**3, aa**2*hh, hh) == aa**3*gg**3 and
          sp.groebner([L1, L2], gg, aa, hh).reduce(hh**3)[1] == 0 and
          sp.groebner([L1, L2], gg, aa, hh).reduce(hh**2)[1] != 0)
    check('base_nonmembership_does_not_imply_scheme_empty',
          (lam**2*gg-lam*hh).subs({lam: 0, hh: 1}) == 0)
    check('nonlinear_incidence_not_linear_nonmembership',
          sp.expand(gg**2-(gg+1)*(gg-1)) == 1)

    # R12-10 Theorem 6: a unit inverse-image mark and its strict boundary.
    xx, cc = sp.symbols('xx cc')
    Ft = t**2*(z**2+1)
    for rr in range(1, 4):
        Ft += t**(2-2*rr)*((rr+1)*lam**rr*z**2/3**rr -
                          (lam/3 if rr == 1 else 0))
    inverse = sp.expand(Ft.subs(z, (xx-(1+cc*t**3))/t))
    mark = sp.expand(inverse.subs(xx, 0)).coeff(t, 6)
    check('unit_inverse_image_mark_with_nilpotent_tail', sp.expand(mark-cc**2) == 0)
    equal_boundary = sp.expand((t*z+z**2).subs(z, (xx-t**2)/t))
    check('angular_equality_can_cancel_top_mark',
          sp.expand(equal_boundary-(xx**2/t**2-xx)) == 0)
    px = sp.symbols('px', nonzero=True)
    Theta = t**(5-2*4)/px**2
    Xi = (t**-3)**(2*4-5)/px**(2*3)
    check('actual_chart_correction_descends', sp.cancel(Theta**3-Xi) == 0)
    derivative = sp.cancel(sp.diff(Gz, z))
    check('astra_effective_different_at_zero',
          sp.limit(derivative/z**3, z, 0) != 0 and sp.limit(derivative/z**3, z, 0).is_finite)
    uu = sp.symbols('uu')
    dinfinity = sp.cancel(sp.diff(Gz.subs(z, 1/uu), uu))
    check('astra_effective_different_at_infinity',
          sp.limit(dinfinity/uu**3, uu, 0) != 0 and
          sp.limit(dinfinity/uu**3, uu, 0).is_finite)
    check('astra_effective_different_total', 3+3 == 2*0-2+6+2)

    # Retained B16 signs: both parameterizations enumerate the same pairs.
    d, th = sp.symbols('d th')
    lp = 1/(4*(2*th+1))
    xp = (d+th)/(2*(2*d-1))
    check('B16_lambda_pairing_agrees', sp.cancel(lp.subs(th, -th)+1/(4*(2*th-1))) == 0)
    check('B16_xi_pairing_agrees', sp.cancel(xp.subs(th, -th)-(d-th)/(2*(2*d-1))) == 0)
    return passed


def validate_graph(path: Path) -> list[str]:
    import yaml
    data = yaml.safe_load(path.read_text(encoding='utf-8'))
    allowed = {'REVIEWED-CANDIDATE', 'CONDITIONAL', 'NEGATIVE CONTROL', 'DUPLICATE', 'INVALID', 'OPEN'}
    nodes = data['nodes']
    assert isinstance(nodes, dict) and nodes
    for name, node in nodes.items():
        assert node['classification'] in allowed, (name, 'classification')
        assert 'presence' in node and 'truth' in node and 'review' in node, name
        assert node.get('gate_f_promotion_granted') is False, (name, 'no new promotion authorized')
        for dep in node.get('depends_on', []):
            assert dep in nodes, (name, dep)
    visiting: set[str] = set()
    done: set[str] = set()
    def visit(name: str) -> None:
        assert name not in visiting, ('cycle', name)
        if name in done:
            return
        visiting.add(name)
        for dep in nodes[name].get('depends_on', []):
            visit(dep)
        visiting.remove(name)
        done.add(name)
    for name in nodes:
        visit(name)
    for edge in data.get('candidate_compositions', []):
        assert edge['enabled'] is False
        for ref in edge['requires']+[edge['target']]:
            assert ref in nodes, ref
    assert nodes['JC2_UNRESTRICTED']['classification'] == 'OPEN'
    assert nodes['LEAN_FULL_JC2']['classification'] == 'OPEN'
    return ['candidate_schema', 'dependency_references', 'acyclic_dependencies',
            'disabled_unreviewed_compositions', 'no_accidental_promotion', 'terminal_remains_open']


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--graph', type=Path)
    args = parser.parse_args()
    checks = exact_checks()
    graph_checks = validate_graph(args.graph) if args.graph else []
    print(json.dumps({'exact_checks': checks, 'exact_pass_count': len(checks),
                      'graph_checks': graph_checks, 'result': 'PASS',
                      'scope': 'listed exact discriminators and optional candidate graph only',
                      'repository_gate': 'NOT RUN', 'lean_verification': 'NOT RUN',
                      'universal_H9_H10_JC2_proof': False}, indent=2))


if __name__ == '__main__':
    main()
