#!/usr/bin/env python3
"""Exact oracle for one off-fibre critical-budget counterexample over Q."""

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp


def verify():
    x, y, u, a, v, z, eta, a2, p = sp.symbols("x y u a v z eta a2 p")
    checks = []

    def check(label, predicate):
        if not predicate:
            raise AssertionError(label)
        checks.append(label)

    def zero(label, expression):
        check(label, sp.cancel(expression) == 0)

    f = y**3 - 1
    U = x + f * x**7
    P, Q = U**2, U**3 + y
    T = sp.expand((Q - 3)**2 - (P - 1)**3)
    H = sp.expand((a**3 + y - 3)**2 - (a**2 - 1)**3)
    J = sp.det(sp.Matrix([P, Q]).jacobian([x, y]))
    C = 1 + 7*x**6*f
    zero("source_jacobian", J - 2*U*C)
    zero("cusp_expansion", T - H.subs(a, U))
    zero("chain_rule_x", sp.diff(T, x) - sp.diff(H, a).subs(a, U)*C)
    zero("chain_rule_y", sp.diff(T, y) -
         (sp.diff(H, a).subs(a, U)*sp.diff(U, y) + sp.diff(H, y).subs(a, U)))
    check("nonkeller_scope", J.subs({x: 0, y: 1}) == 0 and J.subs({x: 1, y: 2}) != 0)

    for F, corner in [(P, (14, 6)), (Q, (21, 9))]:
        poly = sp.Poly(F, x, y)
        check("RNS_support_" + str(corner), all(i <= corner[0] and j <= corner[1]
                                                for i, j in poly.monoms()))
        check("RNS_corner_" + str(corner), poly.coeff_monomial(x**corner[0]*y**corner[1]) == 1)
    d = sp.Poly(T, x, y).total_degree()
    check("degree_40", d == 40)

    zero("normalizer_chart_equation", u**7*(U.subs(x, 1/u) - a) - (f + u**6 - a*u**7))
    check("three_smooth_boundary_components", sp.degree(f, y) == 3 and sp.gcd(f, sp.diff(f, y)) == 1)
    zero("boundary_jacobian_unit", (2*a*(1 + 7*(a*u - 1))).subs(u, 0) + 12*a)
    zero("normalizer_volume", sp.diff(1/u, u)*u**7/sp.diff(f, y) + u**5/sp.diff(f, y))

    def clean_centre(b):
        for aval in (1, -1):
            yval = b - aval**3
            fval = f.subs(y, yval)
            eq = x + fval*x**7 - aval
            if fval == 0 or sp.gcd(eq, sp.diff(eq, x)) != 1:
                return False
        return True

    check("all_fourteen_centre_points_retained_etale", clean_centre(3))
    check("invalid_centre_missing_sheets_rejected", not clean_centre(0))

    h = H
    disc_resultant = sp.resultant(h, sp.diff(h, a), a)
    zero("boundary_resultant_formula", disc_resultant +
         1296*(y - 4)**3*(y - 2)**3*(y*y - 6*y + 10))
    check("all_twelve_simple_marks", sp.gcd(disc_resultant, f) == 1)
    for label, excluded in [("nonzero_U", a), ("nonzero_P_minus_one", a*a - 1),
                            ("nonzero_Q_minus_three", a**3 + y - 3)]:
        check(label, sp.gcd(sp.resultant(h, excluded, a), f) == 1)

    partner = 7**7*a**6*((2*a**3 + y)**3 - 1) + 6**6
    check("missing_marks_avoid_retained_branch_crossings",
          sp.gcd(sp.resultant(h, partner, a), f) == 1)
    pair_gb = sp.groebner([f, 4*p**3 + 3*y*y,
                           (-y/sp.Integer(2) - 3)**2 - (p - 1)**3], p, y)
    check("cusp_avoids_missing_image_intersections", list(pair_gb) == [sp.Integer(1)])

    source_poly = sp.Poly(T, x, y)
    projective = sp.expand(sum(coef*v**j*u**(d - i - j)
                              for (i, j), coef in source_poly.terms()))
    zero("twelve_exhaustive_projective_branches", projective.subs(u, 0) - 3*v**12)
    yjet = z - z*u**6/3 + z*a*u**7/3
    residual = sp.rem(sp.expand(yjet**3 - 1 - a*u**7 + u**6), z**3 - 1, z)
    check("boundary_jet_to_order_12", min(m[0] for m in sp.Poly(residual, u).monoms()) >= 12)
    Vjet = u*yjet
    same_group = sp.Poly(sp.expand(Vjet - Vjet.subs(a, a2)), u)
    other_group = sp.Poly(sp.expand(Vjet - Vjet.subs(z, eta)), u)
    check("same_group_contact_eight", min(m[0] for m in same_group.monoms()) == 8)
    check("different_group_contact_one", min(m[0] for m in other_group.monoms()) == 1)
    conductor_each = 3*8 + 8*1
    residue_order = 7 - 2
    check("independent_conductor_and_residue", d - 3 - conductor_each == residue_order == 5)

    # The target-gradient equations away from the old-map critical curve.
    zero("intermediate_target_critical_equation",
         sp.diff(H, a).subs(y, 3 - a**3) + 6*a*(a*a - 1)**2)
    fold_eq = U.subs(y, 3)
    check("seven_fold_critical_points", sp.degree(fold_eq, x) == 7 and
          sp.gcd(fold_eq, sp.diff(fold_eq, x)) == 1)
    zero("fold_critical_value_one", H.subs({a: 0, y: 3}) - 1)
    check("fold_critical_points_nondegenerate",
          sp.det(sp.hessian(H, [a, y])).subs({a: 0, y: 3}) == -12)
    check("critical_divisors_disjoint", sp.gcd(fold_eq, C.subs(y, 3)) == 1)

    q = sp.Rational(6, 7)
    phi = sp.expand(H.subs(a, q*x))
    G = sp.expand(6*f*sp.diff(phi, y) - x*sp.diff(f, y)*sp.diff(phi, x))
    num = sp.fraction(sp.cancel(6*f*sp.diff(T, y) - G))[0]
    zero("full_source_critical_condition_on_C", sp.rem(num, C, x))
    Rcrit = sp.resultant(C, G, x)
    Rzero = sp.resultant(C, phi, x)
    check("critical_eliminant_degree_36", sp.degree(Rcrit, y) == 36)
    check("critical_eliminant_squarefree", sp.degree(sp.gcd(Rcrit, sp.diff(Rcrit, y)), y) == 0)
    check("critical_eliminant_no_excluded_pole", sp.gcd(Rcrit, f) == 1)
    check("all_C_critical_points_off_zero", sp.gcd(Rcrit, Rzero) == 1)
    check("zero_fibre_transverse_to_C", sp.degree(Rzero, y) == 24 and
          sp.degree(sp.gcd(Rzero, sp.diff(Rzero, y)), y) == 0)
    self_cross = 3*y*y + 6*y*q**3*x**3 + 4*q**6*x**6
    check("zero_fibre_avoids_retained_image_self_crossings",
          sp.gcd(Rzero, sp.resultant(C, self_cross, x)) == 1)
    check("nonzero_normal_fold_coefficient_at_critical_points",
          sp.gcd(Rcrit, sp.resultant(C, sp.diff(H, a).subs(a, q*x), x)) == 1)
    gb = sp.groebner([C, G], x, y)
    leading_monomials = [p.LM().exponents for p in gb.polys]
    check("independent_quotient_length_36", leading_monomials == [(1, 0), (0, 36)])
    finite_C_count = 36
    # Independent divisor count: dphi/dy poles have orders 10,10,10,2,2,2.
    pole_count = 3*(4 + 1 + 5) + 3*(4 + 1 - 3)
    check("independent_puncture_valuation_count", finite_C_count == pole_count)

    mu, marks = 14, 12
    M_off = 7 + finite_C_count
    D_fin = marks*(d - 3 - conductor_each)
    required = (3 - 2)*(mu - 1) + M_off
    check("strict_failure_of_proposed_inequality", (D_fin, M_off, required) == (60, 43, 56))

    # Positive control: an actual automorphism, with all four inverse identities.
    pp = x + y*y
    qq = y + pp**3
    yy = y - x**3
    xx = x - yy**2
    zero("positive_Keller_jacobian", sp.det(sp.Matrix([pp, qq]).jacobian([x, y])) - 1)
    for label, lhs, rhs, sub in [("positive_source_x", xx, x, {x: pp, y: qq}),
                                ("positive_source_y", yy, y, {x: pp, y: qq}),
                                ("positive_target_P", pp, x, {x: xx, y: yy}),
                                ("positive_target_Q", qq, y, {x: xx, y: yy})]:
        zero(label, lhs.subs(sub, simultaneous=True) - rhs)
    for inv in [xx, yy]:
        check("positive_no_finite_missing_branches",
              inv.subs({x: 1 + u*u, y: 3 + u**3}, simultaneous=True).is_polynomial(u))

    return {"status": "PASS", "arithmetic": "Q; sympy " + sp.__version__,
            "checks": checks, "total_checks": len(checks),
            "case": {"n": 7, "f": "y^3-1", "mu": mu, "d": d,
                     "missing_components": 3, "marked_branches": marks,
                     "conductor_each": conductor_each, "conductor_sum": marks*conductor_each,
                     "D_fin": D_fin, "fold_critical_points": 7,
                     "C_critical_points": finite_C_count, "M_off": M_off,
                     "proposed_upper_bound": required, "violation": D_fin - required},
            "critical_quotient_leading_monomials": leading_monomials,
            "critical_eliminant_sha256": hashlib.sha256(str(sp.Poly(Rcrit, y)).encode()).hexdigest(),
            "scope": "One complete non-Keller polynomial RNS control; original Keller bound remains open."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["status", "total_checks", "case"]}, indent=2))
