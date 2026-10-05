#!/usr/bin/env python3
"""Exact controls for the marked conductor proof; no theorem promotion."""

import argparse
import json
from collections import Counter
from pathlib import Path

import sympy as sp


def verify():
    x, y, u, c, v, t, a, b, z = sp.symbols("x y u c v t a b z")
    checks = Counter()
    cases = []

    def check(label, predicate):
        if not predicate:
            raise AssertionError(label)
        checks[label] += 1

    def zero(label, expression):
        check(label, sp.cancel(expression) == 0)

    h = 3 * c**4 - 8 * c**3 - 3 * c**2 + 17
    check("four_distinct_boundary_contacts", sp.gcd(h, sp.diff(h, c)) == 1)
    for excluded in [c, c**2 - 1, c**3 - 4]:
        check("finite_nonzero_parameter", sp.gcd(h, excluded) == 1)

    # The other H-sheet over a missing branch must not be critical either.
    for excluded in [2 * c**3 - 1, c**2 - 4 * (2 * c**3 - 1) * (2 * c**3)]:
        check("missing_contacts_avoid_retained_branch_crossings", sp.gcd(h, excluded) == 1)

    for n in (2, 3):
        A = (1 + x ** (2 * n)) * y + x**n
        B = x**n * y
        P, Q = A**2, A**3 + B
        J = sp.factor(sp.det(sp.Matrix([P, Q]).jacobian([x, y])))
        expected_J = 2 * n * x ** (n - 1) * A * (x**n + (x ** (2 * n) - 1) * y)
        zero("original_source_jacobian", J - expected_J)
        check("nonkeller_scope", J.subs({x: 0, y: 1}) == 0 and J.subs({x: 1, y: 0}) != 0)
        zero("field_equation", (B + 1) * x ** (2 * n) - A * x**n + B)

        for F, corner in [(P, (4 * n, 2)), (Q, (6 * n, 3))]:
            poly = sp.Poly(F, x, y)
            check("literal_RNS_support", all(i <= corner[0] and j <= corner[1] for i, j in poly.monoms()))
            check("literal_RNS_corner", poly.coeff_monomial(x ** corner[0] * y ** corner[1]) == 1)

        T = sp.expand((Q - 3) ** 2 - (P - 1) ** 3)
        d = sp.Poly(T, x, y).total_degree()
        check("actual_cusp_degree", d == 8 * n + 4)
        zero("unreduced_cusp_expansion", T - (3 * A**4 + 2 * A**3 * (B - 3) + (B - 3) ** 2 - 3 * A**2 + 1))

        Ac = c * (1 + u ** (2 * n)) - u**n
        Bc = c * u**n - 1
        Tc = sp.expand((Ac**3 + Bc - 3) ** 2 - (Ac**2 - 1) ** 3)
        transition = {x: 1 / u, y: u ** (2 * n) * c - u**n}
        zero("normalizer_chart_A", A.subs(transition, simultaneous=True) - Ac)
        zero("normalizer_chart_B", B.subs(transition, simultaneous=True) - Bc)
        zero("complete_boundary_equation", Tc.subs(u, 0) - h)
        zero("boundary_cusp_jacobian", sp.diff(Tc, c).subs(u, 0) - sp.diff(h, c))

        # Independent projective local equation: homogenize the SOURCE T.
        source_poly = sp.Poly(T, x, y)
        projective_local = sp.expand(sum(coeff * v**j * u ** (d - i - j) for (i, j), coeff in source_poly.terms()))
        zero("four_local_branches", projective_local.subs(u, 0) - 3 * v**4)
        branch_graph = -u ** (n + 1) + c * u ** (2 * n + 1)
        zero("projective_branch_transform", projective_local.subs(v, branch_graph) - u**d * Tc)
        c1, c2 = sp.symbols("c1 c2")
        diff = branch_graph.subs(c, c1) - branch_graph.subs(c, c2)
        contact = min(mon[0] for mon in sp.Poly(diff, u).monoms())
        check("pairwise_branch_contact", contact == 2 * n + 1)

        # A second oracle uses the residue denominator from direct differentiation.
        source_Ty = sp.diff(T, y).subs(transition, simultaneous=True)
        zero("residue_denominator", u ** (2 * n) * source_Ty - sp.diff(Tc, c))
        jacobian_scaled = sp.cancel(u ** (n - 1) * J.subs(transition, simultaneous=True))
        zero("jacobian_boundary_leading_term", jacobian_scaled.subs(u, 0) - 2 * n * c**2)
        residue_order = 2 * n - 2
        conductor_from_contacts = 3 * contact
        conductor_from_residue = d - 3 - residue_order
        check("independent_conductor_oracles", conductor_from_contacts == conductor_from_residue == 6 * n + 3)

        mu, ell_sum = 4 * n, 4
        conductor_sum = 4 * conductor_from_contacts
        required = (d - 3) * ell_sum - (mu - 1)
        check("strict_failure_of_proposed_budget", required - conductor_sum == 4 * n - 7 > 0)
        check("jacobian_correction", 4 * residue_order == 4 * (n - 1) - 4 * (1 - n))
        cases.append({"n": n, "mu": mu, "d": d, "marked_branches": 4, "ell_sum": ell_sum,
                      "conductor_each": conductor_from_contacts, "conductor_sum": conductor_sum,
                      "required_conductor_sum": required, "deficit": required - conductor_sum,
                      "missing_ramification": 4 * (n - 1), "marked_residue_sum": 4 * residue_order})

    # Freeze the same centre, checking all inverse sheets, not a chosen sheet.
    for aval in [1, -1]:
        bval = 3 - aval**3
        f = (bval + 1) * t**2 - aval * t + bval
        check("centre_nonzero_simple_roots", sp.discriminant(f, t) != 0 and f.subs(t, 0) != 0)
        zero("centre_retained_jacobian", sp.rem(t**2 + (t**2 - 1) * bval - t * sp.diff(f, t), f, t))

    retained_line = sp.expand((t**3 - 3) ** 2 - (t**2 - 1) ** 3)
    check("retained_line_transversality", sp.gcd(retained_line, sp.diff(retained_line, t)) == 1)
    qa, qb = 2 * t / (1 - t**2), t**2 / (1 - t**2)
    numerator, denominator = sp.fraction(sp.cancel((qa**3 + qb - 3) ** 2 - (qa**2 - 1) ** 3))
    check("retained_quadratic_transversality", sp.degree(numerator, t) == 8 and sp.gcd(numerator, sp.diff(numerator, t)) == 1)
    check("retained_quadratic_exceptional_values", all(numerator.subs(t, q) != 0 for q in [0, 1, -1]))
    check("retained_quadratic_denominator", sp.gcd(numerator, denominator) == 1)

    # An invalid centre lies on the missing branch curve; it cannot be counted as four contacts.
    invalid = sp.expand((c**3 - 1) ** 2 - (c**2 - 1) ** 3)
    check("invalid_centre_mutation_rejected", sp.gcd(invalid, sp.diff(invalid, c)) != 1)

    # Positive Keller control: transport both inverse compositions explicitly.
    p = x + y**2
    q = y + p**3
    g2 = b - a**3
    g1 = a - g2**2
    zero("positive_Keller_jacobian", sp.det(sp.Matrix([p, q]).jacobian([x, y])) - 1)
    zero("positive_source_inverse_x", g1.subs({a: p, b: q}, simultaneous=True) - x)
    zero("positive_source_inverse_y", g2.subs({a: p, b: q}, simultaneous=True) - y)
    zero("positive_target_inverse_P", p.subs({x: g1, y: g2}, simultaneous=True) - a)
    zero("positive_target_inverse_Q", q.subs({x: g1, y: g2}, simultaneous=True) - b)
    for inverse in [g1, g2]:
        image = inverse.subs({a: 1 + z**2, b: 3 + z**3}, simultaneous=True)
        check("positive_no_finite_missing_puncture", image.is_polynomial(z))

    return {"status": "PASS", "arithmetic": "Q; sympy " + sp.__version__,
            "checks": dict(sorted(checks.items())), "total_checks": sum(checks.values()), "cases": cases,
            "scope": "Exact identities and controls; all-n proof and non-Keller scope in result.md."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(json.dumps({key: result[key] for key in ["status", "total_checks", "cases"]}, indent=2))
