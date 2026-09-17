#!/usr/bin/env python3
"""Exact regressions for R12-06. NOT a geometric existence proof.

Independent oracles: implicit-curve intersections vs parameter pullbacks;
explicit finite sets vs bit masks; generated monodromy orbits vs fixed points;
Euler additivity vs Riemann-Hurwitz. All calculations are exact.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path
from typing import Iterable

import sympy as sp

COUNTS: Counter[str] = Counter()


def check(group: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(f"Failed assertion in {group}")
    COUNTS[group] += 1


def equal(group: str, lhs: sp.Expr, rhs: sp.Expr) -> None:
    check(group, sp.expand(lhs - rhs) == 0)


def order_zero(expr: sp.Expr, variable: sp.Symbol) -> int:
    numerator, denominator = sp.cancel(expr).as_numer_denom()
    if numerator == 0:
        raise ValueError("The zero function has no finite vanishing order")
    def polynomial_order(value: sp.Expr) -> int:
        return min(monomial[0] for monomial, coefficient in
                   sp.Poly(value, variable).terms() if coefficient != 0)
    return polynomial_order(numerator) - polynomial_order(denominator)


def homogeneous(poly: sp.Expr, u: sp.Symbol, v: sp.Symbol,
                z: sp.Symbol, degree: int) -> sp.Expr:
    return sp.expand(sum(coefficient * u**i * v**j * z**(degree-i-j)
                         for (i, j), coefficient in sp.Poly(poly, u, v).terms()))


def test_intersections() -> None:
    t, s, u, v, z = sp.symbols("t s u v z")
    fixtures = [
        (t, t**2+1, v-u**2-1),
        (t**2, t**3, v**2-u**3),
        (t**2-1, t*(t**2-1), v**2-u**2*(u+1)),
        (t**3, t**5, v**3-u**5),
        (t, t**4+t**2+1, v-u**4-u**2-1),
    ]
    for p, q, implicit in fixtures:
        d = max(int(sp.degree(p,t)), int(sp.degree(q,t)))
        equal("implicit_parameter_oracle", implicit.subs({u:p,v:q}), sp.S(0))
        check("implicit_parameter_oracle", sp.Poly(implicit,u,v).total_degree() == d)
        elimination = sp.resultant(p-u,q-v,t)
        ratio = sp.cancel(elimination/implicit)
        check("implicit_parameter_oracle", ratio != 0 and not ratio.free_symbols)
        projective = homogeneous(implicit,u,v,z,d)
        for a,b,c in itertools.product((-1,0,1), repeat=3):
            if a == b == 0:
                continue
            pullback = sp.expand(a*p+b*q+c)
            k = int(sp.degree(pullback,t))
            check("line_nonavoidance", 1 <= k <= d)
            if b:
                finite = implicit.subs(v,(-a*u-c)/sp.Integer(b))
                actual_degree = int(sp.degree(finite,u))
                at_infinity = projective.subs(
                    {u:sp.S(1),v:(-a-c*z)/sp.Integer(b)}, simultaneous=True)
            else:
                finite = implicit.subs(u,-sp.Rational(c,a))
                actual_degree = int(sp.degree(finite,v))
                at_infinity = projective.subs(
                    {u:-sp.Rational(c,a)*z,v:sp.S(1)}, simultaneous=True)
            check("implicit_vs_parametric_intersection", actual_degree == k)
            check("implicit_vs_parametric_intersection", order_zero(at_infinity,z) == d-k)
            check("homogeneous_pullback_order", order_zero(s**d*pullback.subs(t,1/s),s) == d-k)
        ratio_lead = sp.Poly(p,t).nth(d)/sp.Poly(q,t).nth(d)
        residual = sp.expand(p-ratio_lead*q)
        k = int(sp.degree(residual,t))
        ou = order_zero((residual/q).subs(t,1/s),s)
        oz = order_zero((1/q).subs(t,1/s),s)
        check("infinity_tangent", (ou,oz) == (d-k,d) and 0 < ou < oz)
        local = sp.Poly(projective.subs({u:u+ratio_lead,v:1}, simultaneous=True),u,z)
        min_degree = min(sum(mon) for mon,coef in local.terms() if coef != 0)
        tangent = sp.expand(sum(coef*u**i*z**j for (i,j),coef in local.terms()
                                if i+j == min_degree))
        check("implicit_tangent_oracle", not tangent.has(u) and tangent.has(z))
    # A nonbirational parameter: parametrization degree must not be confused
    # with curve degree in the intersection proposition.
    res = sp.resultant(t**2-u,t**4+1-v,t)
    equal("nonbirational_warning", res, (u**2+1-v)**2)
    hyperbola = u*v-z**2
    equal("hyperbola_two_places", hyperbola.subs(u,0), -z**2)
    equal("hyperbola_two_places", hyperbola.subs({u:0,z:1}), sp.S(-1))
    equal("hyperbola_two_places", (u*v-1).subs({u:t,v:1/t}), sp.S(0))
    # The two distinct projective points at infinity.
    equal("hyperbola_two_places", hyperbola.subs({u:1,v:0,z:0}), sp.S(0))
    equal("hyperbola_two_places", hyperbola.subs({u:0,v:1,z:0}), sp.S(0))


def test_submersions_and_inverses() -> None:
    x,y,r,s,a = sp.symbols("x y r s a")
    f = x-x**2*y
    equal("submersion_control", (1+2*x*y)*sp.diff(f,x)-4*y**2*sp.diff(f,y), sp.S(1))
    equal("submersion_control", f.subs(x,0), sp.S(0))
    equal("submersion_control", f.subs(y,1/x), sp.S(0))
    equal("critical_product_control", sp.diff(x*(x-a),x).subs(x,a/2), sp.S(0))
    for mu in range(2,8):
        poly = sp.prod(x-j for j in range(mu))
        check("critical_product_control", sp.degree(sp.diff(poly,x),x) == mu-1)
    for n,k in ((1,1),(2,2),(2,3),(3,2)):
        p=x+y**n
        q=y+p**k
        g2=s-r**k
        g1=r-g2**n
        equal("keller_automorphisms", sp.diff(p,x)*sp.diff(q,y)-sp.diff(p,y)*sp.diff(q,x), sp.S(1))
        for lhs,rhs in ((g1.subs({r:p,s:q},simultaneous=True),x),
                        (g2.subs({r:p,s:q},simultaneous=True),y),
                        (p.subs({x:g1,y:g2},simultaneous=True),r),
                        (q.subs({x:g1,y:g2},simultaneous=True),s)):
            equal("four_inverse_identities",lhs,rhs)
    # Local blowup of a transverse Keller base point: slope is a coordinate.
    t,w = sp.symbols("t w")
    equal("exceptional_section", sp.cancel((t*w)/t), w)
    equal("exceptional_section", sp.diff(w,w), sp.S(1))
    for d1,d2 in itertools.product(range(1,20),repeat=2):
        check("stein_degree_product_control", (d1*d2 != 1) or (d1 == d2 == 1))


def explicit_intersection(sets: Iterable[set[int]], universe: set[int]) -> set[int]:
    result = set(universe)
    for subset in sets:
        result.intersection_update(subset)
    return result


def test_retained_sets() -> None:
    for mu in range(1,5):
        full = (1<<mu)-1
        universe = set(range(mu))
        sets = [{i for i in range(mu) if mask & (1<<i)} for mask in range(1<<mu)]
        for count in range(5):
            for masks in itertools.product(range(1<<mu),repeat=count):
                retained = explicit_intersection((sets[m] for m in masks),universe)
                bit_intersection = full
                for mask in masks:
                    bit_intersection &= mask
                check("sets_vs_bit_masks", len(retained) == bit_intersection.bit_count())
                loss = sum(mu-len(sets[m]) for m in masks)
                check("universal_bound_finite_controls", len(retained) >= mu-loss)
                check("strict_loss_consumer_controls", loss >= mu or len(retained) > 0)
    sets = [{0,1}]*3
    loss = sum(3-len(s) for s in sets)
    check("loss_bound_not_necessary", loss == 3 and explicit_intersection(sets,{0,1,2}) == {0,1})


def orbit(point: int, generators: tuple[tuple[int,...],...]) -> set[int]:
    reached = {point}
    frontier = {point}
    while frontier:
        next_points = {g[x] for x in frontier for g in generators}-reached
        reached.update(next_points)
        frontier = next_points
    return reached


def test_monodromy() -> None:
    for mu in range(1,5):
        permutations = list(itertools.permutations(range(mu)))
        for g,h in itertools.product(permutations,repeat=2):
            for point in range(mu):
                fixed = g[point] == point and h[point] == point
                check("fixed_vs_generated_orbit", fixed == (orbit(point,(g,h)) == {point}))
    # Two punctures, each with a retained sheet, but no common retained sheet.
    g,h = (1,0,2),(0,2,1)
    az,aw = {2},{0}
    check("retention_not_pointwise", bool(az) and bool(aw) and not (az & aw))
    check("retention_not_pointwise", all(g[i] == i for i in az) and all(h[i] == i for i in aw))
    check("retention_not_pointwise", orbit(0,(g,h)) == {0,1,2})
    # Open immersion C* -> A1: the missing unramified sheet is fixed but absent.
    fixed,retained = {0},set()
    check("fixed_is_not_finite_return", bool(fixed) and not retained)


def test_euler_and_ramification() -> None:
    d,e,g,r,mu,N = sp.symbols("d e g r mu N")
    rh = (2*g-2)-(-d+e-r)
    equal("riemann_hurwitz_symbolic", (2-2*g-r)-(d-e), -rh)
    n1,n2,n3=sp.symbols("n1 n2 n3")
    equal("covering_euler_symbolic", mu*(1-3)+n1+n2+n3,
          mu-((mu-n1)+(mu-n2)+(mu-n3)))
    for degree in range(1,21):
        # t^degree: C* -> C*, viewed as an etale map to A1 missing zero.
        pole_indices=[degree]
        finite_indices=[degree]
        epsilon=sum(finite_indices)
        total_ram=sum(j-1 for j in pole_indices+finite_indices)
        check("actual_curve_cover_controls", -2 == -2*degree+total_ram)
        check("actual_curve_cover_controls", 0 == degree-epsilon)
        # Also remove all degree roots of t^degree=1; these are UNRAMIFIED
        # finite-image punctures and must be counted with weight 1.
        finite_indices=[degree]+[1]*degree
        epsilon=sum(finite_indices)
        boundary_count=1+len(finite_indices)
        total_ram=sum(j-1 for j in pole_indices+finite_indices)
        check("unramified_missing_points", -2 == -2*degree+total_ram)
        check("unramified_missing_points", 2-boundary_count == degree-epsilon == -degree)
        check("unramified_missing_points", sum(j-1 for j in finite_indices) != epsilon)
    # Overlap oracle: explicit finite strata of two axes, not an unchecked sum.
    axis_chi,origin_chi,punctured_axis_chi=1,1,0
    true_loss=2*punctured_axis_chi+origin_chi
    naive_loss=2*axis_chi
    corrected_loss=naive_loss+(1-1-1)
    check("overlap_correction", true_loss == corrected_loss == 1)
    check("overlap_correction", naive_loss != true_loss)
    # Exact numerical control, not an asserted Keller realization.
    mu0,D0,exceptional=3,5,[3]*4
    r0=len(exceptional)
    integral_loss=(2-r0)*D0+sum(exceptional)
    integral_chi=(2-r0)*(mu0-D0)+sum(mu0-v for v in exceptional)
    check("scalar_pencil_control", integral_loss == mu0-1)
    check("scalar_pencil_control", integral_chi == mu0+1)
    check("scalar_pencil_control", min([D0]+exceptional) >= mu0)
    check("scalar_pencil_control", (r0-2)*(D0-mu0) == mu0+1)
    equal("pencil_budget_symbolic", (2-r)*(mu-N), (r-2)*(N-mu))
    for m in range(1,21):
        for generic_loss in range(m,50):
            for exceptional_count in (0,1,2):
                lower_bound=(2-exceptional_count)*generic_loss+exceptional_count*m
                check("few_exceptional_directions_controls", lower_bound > m-1)


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path,help="write deterministic evidence report")
    args=parser.parse_args()
    test_intersections()
    test_submersions_and_inverses()
    test_retained_sets()
    test_monodromy()
    test_euler_and_ramification()
    report={
        "result":"PASS",
        "assertions":sum(COUNTS.values()),
        "groups":dict(sorted(COUNTS.items())),
        "scope":"exact regressions and finite combinatorial controls; written proofs separate",
        "does_not_prove":["universal retained-sheet existence","unrestricted JC2",
                          "quoted geometric foundations","Keller realization of numerical controls"],
    }
    if args.json:
        args.json.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
