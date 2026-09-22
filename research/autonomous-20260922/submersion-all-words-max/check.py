#!/usr/bin/env python3
"""Finite original-chart oracles; no all-word or Laurent classification test."""

import json
from pathlib import Path

import sympy as sp

x, w, t = sp.symbols("x w t")


def has_no_critical_point(polynomial, variables):
    gradient = [sp.diff(polynomial, variable) for variable in variables]
    basis = sp.groebner(gradient, *variables, domain=sp.QQ)
    return len(basis.polys) == 1 and basis.polys[0].as_expr() == 1


def main():
    cases = [
        ("basic_positive", w, x, True),
        ("resonant_positive", w + 1, 2 * x, True),
        ("translated_resonant_positive", 4 * w + 2, x, True),
        ("nonlinear_completion", w, x + w, False),
        ("translated_completion", w, x + 1, False),
        ("mixed_affine_frame", x + w, x + 2 * w, False),
        ("nonconstant_resonant_p", 4 * w + x, x, False),
        ("constant_branch_mutation", 4 * w, x, False),
    ]
    charts = (t * (x**2 * t - 1), t * (1 + x**2 * t))
    results = []
    for name, u, v, expected in cases:
        jac = sp.expand(sp.diff(u, x) * sp.diff(v, w)
                        - sp.diff(u, w) * sp.diff(v, x))
        assert jac != 0 and not jac.free_symbols, (name, "automorphism sample")
        f = sp.expand(u + u**2 * v**2)
        assert has_no_critical_point(f, (x, w)), (name, "plane seed")
        chart_results = []
        for chart_w in charts:
            chart_f = sp.expand(f.subs(w, chart_w))
            actual = has_no_critical_point(chart_f, (x, t))
            assert actual == expected, (name, chart_w, actual, expected)
            chart_results.append(actual)
        results.append({
            "name": name,
            "plane_submersion": True,
            "chart_submersions": chart_results,
            "retained_degree": int(sp.degree(f.subs(x, 0), w)),
        })
    Path(__file__).with_name("results.json").write_text(
        json.dumps(results, indent=2) + "\n"
    )
    print(f"PASS: {len(cases)} plane seeds and {2 * len(cases)} actual-chart ideals")


if __name__ == "__main__":
    main()
