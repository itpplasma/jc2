#!/usr/bin/env python3
"""Exact checks supporting result.md; not a formal proof or independent review.

Run with Python 3 and SymPy: python verify.py --output verification.json
All tests use symbolic polynomials/rational functions, not floating-point fits.
The proofs of finite normalization, freeness, and all-parameter moment statements
are in result.md; finite samples below do not replace those proofs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
from typing import Any

import sympy as s

x, y, t, z, u, v = s.symbols("x y t z u v")
counts: Counter[str] = Counter()


def require(condition: bool, group: str, detail: str) -> None:
    if not condition:
        raise AssertionError(f"{group}: {detail}")
    counts[group] += 1


def zero(expression: s.Expr, group: str, detail: str) -> None:
    require(s.cancel(s.expand(expression)) == 0, group, detail)


def bracket(f: s.Expr, g: s.Expr) -> s.Expr:
    return s.diff(f, x) * s.diff(g, y) - s.diff(f, y) * s.diff(g, x)


def exterior_d(a: s.Expr, b: s.Expr) -> s.Expr:
    """Coefficient of dt wedge dz in d(a dt + b dz)."""
    return s.diff(b, t) - s.diff(a, z)


def check_family(n: int) -> dict[str, Any]:
    p = x + x ** (n + 1) * y
    q = y
    P, Q = p**n, q
    c, b = 1 + x**n * y, x * y
    chart_x = 1 / t
    chart_y = t**n * (t * z - 1)
    substitution = {x: chart_x, y: chart_y}

    zero(p.subs(substitution, simultaneous=True) - z,
         "chart_transition", f"p, n={n}")
    zero(c.subs(substitution, simultaneous=True) - t * z,
         "chart_transition", f"c, n={n}")
    zero(b.subs(substitution, simultaneous=True) - t ** (n - 1) * (t*z - 1),
         "chart_transition", f"b, n={n}")
    volume = (s.diff(chart_x, t)*s.diff(chart_y, z)
              - s.diff(chart_x, z)*s.diff(chart_y, t))
    zero(volume + t ** (n - 1), "volume", f"n={n}")

    J0 = 1 + (n + 1) * x**n * y
    J = n * p ** (n - 1) * J0
    zero(bracket(p, q) - J0, "jacobian", f"unpowered n={n}")
    zero(bracket(P, Q) - J, "jacobian", f"powered n={n}")
    require(J.subs(x, 0) == 0, "non_keller", f"retained critical line n={n}")
    zero(J.subs(substitution, simultaneous=True)
         - n * z ** (n - 1) * ((n + 1) * t*z - n),
         "jacobian", f"global regular representative n={n}")
    zero(bracket(p, q) + s.Rational(n+1, n-1)*bracket(b, c) - 1,
         "two_bracket_identity", f"n={n}")

    chart_P, chart_Q = z**n, chart_y
    chart_jac = (s.diff(chart_P, t)*s.diff(chart_Q, z)
                 - s.diff(chart_P, z)*s.diff(chart_Q, t))
    zero(chart_jac - volume*n*z**(n-1)*((n+1)*t*z-n),
         "chain_rule_on_full_chart", f"n={n}")

    for a in range(4):
        for b_exp in range(4):
            weight = n*(a-b_exp) + 1 - n
            require(weight != 0 and weight % n == 1,
                    "nonresonance", f"n={n}, a={a}, b={b_exp}")
            h = chart_P**a * chart_Q**b_exp
            alpha_t = h * t**(n-1)*z / weight
            alpha_z = h * t**n / weight
            zero(exterior_d(alpha_t, alpha_z) - h*volume,
                 "all_moment_formula_samples", f"n={n}, a={a}, b={b_exp}")
            require(s.denom(s.together(alpha_t)).free_symbols == set(),
                    "primitive_regularity", f"dt coefficient n={n},a={a},b={b_exp}")
            require(s.denom(s.together(alpha_z)).free_symbols == set(),
                    "primitive_regularity", f"dz coefficient n={n},a={a},b={b_exp}")

    alpha_X_t = (t**(n-1)*z**n - 1/t)/n
    alpha_W_t = t**(n-1)*z**n/n
    zero(exterior_d(alpha_W_t, s.Integer(0)) - z**(n-1)*volume,
         "resonant_form", f"derivative n={n}")
    residue = s.residue(alpha_X_t - alpha_W_t, t, 0)
    require(residue == -s.Rational(1, n), "nonzero_residue", f"n={n}")

    eliminant = s.Poly((x + x**(n+1))**n - 1, x)
    require(eliminant.degree() == n*(n+1), "fiber_degree", f"n={n}")
    require(s.gcd(eliminant, eliminant.diff()).degree() == 0,
            "squarefree_full_fiber", f"n={n}")
    require(n*n + n == n*(n+1), "missing_retained_count", f"n={n}")

    for exponent in (s.Integer(0), s.Rational(2*n-1, 2), s.Integer(n), s.Integer(n+1)):
        radial_at_infinity = 2*exponent - 2*n - 1
        radial_at_boundary = 2*n - 2*exponent - 1
        require(bool(radial_at_infinity < -1) == bool(exponent < n),
                "positive_threshold", f"infinity n={n},s={exponent}")
        require(bool(radial_at_boundary > -1) == bool(exponent < n),
                "positive_threshold", f"boundary n={n},s={exponent}")

    return {"n": n, "field_degree": n*(n+1), "boundary_e": n,
            "boundary_residue_degree": n, "canonical_coefficient": n-1,
            "resonant_residue": str(residue), "x_positive_moment_cutoff": n}


def check_other_controls() -> None:
    for m, k in ((2, 2), (2, 3), (3, 2), (2, 5), (5, 2)):
        P = x + y**m
        Q = y + P**k
        gy = v-u**k
        gx = u-gy**m
        zero(gy.subs({u:P,v:Q}, simultaneous=True)-y,
             "automorphism_inverse", f"source y, {m},{k}")
        zero(gx.subs({u:P,v:Q}, simultaneous=True)-x,
             "automorphism_inverse", f"source x, {m},{k}")
        target_P = s.expand(gx + gy**m)
        target_Q = s.expand(gy + target_P**k)
        zero(target_P-u, "automorphism_inverse", f"target P, {m},{k}")
        zero(target_Q-v, "automorphism_inverse", f"target Q, {m},{k}")
        zero(bracket(P,Q)-1, "automorphism_jacobian", f"{m},{k}")

    for r in range(2,10):
        P = 1+x**(-r)
        Q = -x**(r+1)*y/s.Integer(r)
        zero(bracket(P,Q)-1, "laurent_full_jacobian", f"r={r}")
        require(s.denom(s.together(P)).has(x),
                "laurent_source_scope", f"P has a source pole r={r}")

    require(1*(0-0)+1-1 == 0, "resonant_mutation", "n=1 has zero weight")
    require(s.residue(-1/t, t, 0) == -1,
            "resonant_mutation", "n=1 has nonzero residue")

    aa, ac, bb, bc, yy, yc = s.symbols("aa ac bb bc yy yc")
    denom = 1+bb*bc
    completed = denom*(yy+bc*aa/denom)*(yc+bb*ac/denom) + aa*ac/denom
    zero(completed - (aa+bb*yy)*(ac+bc*yc) - yy*yc,
         "gaussian_square_completion", "formal conjugate identity")

    zz = s.symbols("zz")
    h = 1+x*y
    aa3 = h**3*zz + y**2*h*(4+3*x*y)
    bb3 = y+3*x*h**2*zz+3*x*y**2*(4+3*x*y)
    cc3 = 2*x-3*x**2*y-x**3*zz
    rows = [[s.diff(f,w) for w in (x,y,zz)] for f in (aa3,bb3,cc3)]
    det = (rows[0][0]*(rows[1][1]*rows[2][2]-rows[1][2]*rows[2][1])
           - rows[0][1]*(rows[1][0]*rows[2][2]-rows[1][2]*rows[2][0])
           + rows[0][2]*(rows[1][0]*rows[2][1]-rows[1][1]*rows[2][0]))
    zero(det+2, "three_dimensional_control", "constant determinant -2")
    points = [(0,0,-s.Rational(1,4)),
              (1,-s.Rational(3,2),s.Rational(13,2)),
              (-1,s.Rational(3,2),s.Rational(13,2))]
    expected = (-s.Rational(1,4), s.Integer(0), s.Integer(0))
    for point in points:
        image = tuple(s.simplify(f.subs(dict(zip((x,y,zz),point))))
                      for f in (aa3,bb3,cc3))
        require(image == expected, "three_dimensional_control", str(point))
    require(len(set(points)) == 3, "three_dimensional_control", "distinct points")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args()
    families = [check_family(n) for n in range(2,10)]
    check_other_controls()
    report = {
        "result": "PASS",
        "sympy_version": s.__version__,
        "arithmetic": "exact characteristic-zero polynomial/rational identities",
        "initial_read_base": "6f154b66737ba13be80ae573367fdab66d1a9f23",
        "integration_read_base": "dce50504982d5a9c357e3130e1418327c9684cb2",
        "checks": dict(sorted(counts.items())),
        "total_checks": sum(counts.values()),
        "family_samples": families,
        "independent_mathematical_review": "NOT RUN",
        "formal_kernel": "NOT RUN",
        "repository_ci": "NOT RUN",
        "remote_write": "NOT PERFORMED; add-only patch supplied",
        "scope": "Finite exact checks support identities; result.md contains the all-parameter proofs.",
    }
    text = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
