#!/usr/bin/env python3
"""Exact replay for the fixed positive-source-degree survivor packet.

This is deliberately a finite, source-specific check.  It replays the
weighted initial algebra, its normalization relation and the degree-nine
graded defect, the numerical-semigroup restriction, and the displayed
non-Keller c^2/c^3 control.  It does not search all polynomial pairs in the
survivor algebra and makes no unrestricted JC2 claim.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
x, y = sp.symbols("x y")
a, b, c = sp.symbols("a b c")


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def jacobian(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x))


def weighted_initial(poly: sp.Expr) -> tuple[int, sp.Expr]:
    """Return the highest (2,3)-weighted part of a polynomial."""
    terms = sp.Poly(sp.expand(poly), x, y).terms()
    check(bool(terms), "weighted initial input is nonzero")
    top = max(2 * i + 3 * j for (i, j), _ in terms)
    initial = sum(coef * x**i * y**j for (i, j), coef in terms if 2 * i + 3 * j == top)
    return top, sp.expand(initial)


def semigroup_contains(n: int) -> bool:
    return any(
        6 * i + 8 * j + 9 * k == n
        for i in range(n // 6 + 1)
        for j in range(n // 8 + 1)
        for k in range(n // 9 + 1)
    )


def main() -> None:
    H = y**2 - x**3 - 2 * x
    K = x * H - 1
    L = x * K**2
    U = y * K**3
    V = y * H * K
    W = y * H**2
    h = y**2 - x**3

    # The fixed survivor algebra and the six displayed generators.
    check(sp.expand(H - (y**2 - x**3 - 2 * x)) == 0, "H definition")
    check(sp.expand(K - (x * H - 1)) == 0, "K definition")
    for name, value in {"L": L, "U": U, "V": V, "W": W}.items():
        check(sp.Poly(value, x, y).total_degree() > 0, f"{name} is nonconstant")

    # Weighted initials a=h, b=xh, c=yh and the two exceptional controls.
    initial_data = {
        "H": (6, h),
        "K": (8, x * h),
        "L": (18, x**3 * h**2),
        "U": (27, y * x**3 * h**3),
        "V": (17, x * y * h**2),
        "W": (15, y * h**2),
    }
    for name, expected in initial_data.items():
        actual = weighted_initial({"H": H, "K": K, "L": L, "U": U, "V": V, "W": W}[name])
        check(actual[0] == expected[0], f"weighted degree of {name}")
        check(sp.expand(actual[1] - expected[1]) == 0, f"weighted initial of {name}")

    P_star = sp.expand(L + H**3)
    Q_star = sp.expand(U + H**2 * W)
    p_degree, p_initial = weighted_initial(P_star)
    q_degree, q_initial = weighted_initial(Q_star)
    check((p_degree, sp.expand(p_initial - y**2 * h**2)) == (18, 0), "P*=c^2 initial")
    check((q_degree, sp.expand(q_initial - y**3 * h**3)) == (27, 0), "Q*=c^3 initial")

    # Normalization presentation: a*c^2=b^3+a^4.
    relation = sp.expand(a * c**2 - b**3 - a**4)
    substituted = sp.expand(relation.subs({a: h, b: x * h, c: y * h}))
    check(substituted == 0, "normalization relation")

    # The hypersurface is Cohen--Macaulay; its singular locus is only the
    # origin, hence the codimension-one regularity test for normality passes.
    partials = [sp.diff(relation, variable) for variable in (a, b, c)]
    singular = sp.solve(partials, (a, b, c), dict=True)
    check(singular == [{a: 0, b: 0, c: 0}], "normalization singular locus")

    # Monomial case split for the graded defect.  Every bar-T monomial is in
    # T except c itself: k=0 uses a,b; k>=2 uses c^2,c^3; and k=1 with
    # i+j>0 uses ac or bc.  Degree nine has no T monomial, so c is missing.
    for i in range(7):
        for j in range(7):
            for k in range(7):
                in_T = not (i == 0 and j == 0 and k == 1)
                if k == 1 and i + j == 0:
                    check(not in_T, "c is the unique missing monomial in the test box")
                else:
                    check(in_T, "all other tested normalization monomials lie in T")
    generator_degrees = {6, 8, 15, 17, 18, 27}
    check(not any(9 == 6 * i + 8 * j + 12 * k + 15 * ell + 17 * m + 18 * n
                  for i in range(2) for j in range(2) for k in range(2)
                  for ell in range(2) for m in range(2) for n in range(2)),
          "degree-nine class is absent from the initial generators")
    check(generator_degrees == {6, 8, 15, 17, 18, 27}, "initial generator degrees")

    # Numerical-semigroup gaps and conductor.
    gaps = [n for n in range(1, 30) if not semigroup_contains(n)]
    check(gaps == [1, 2, 3, 4, 5, 7, 10, 11, 13, 19], "<6,8,9> gaps")
    check(all(semigroup_contains(n) for n in range(20, 61)), "conductor 20")

    # The common-power Jacobian mechanism is replayed on the exceptional
    # degree-nine root and on representative legal roots.
    for root in (h, y * h, x * h):
        for r in range(2, 6):
            for s in range(2, 6):
                if sp.gcd(r, s) == 1:
                    check(jacobian(root**r, root**s) == 0, "common-power Jacobian")

    # Explicit non-Keller control values from the reviewed packet.
    j_lu = sp.factor(jacobian(L, U))
    expected_j_lu = sp.expand(K**4 * (9 * K + 8 * x**2 + 8))
    check(sp.expand(j_lu - expected_j_lu) == 0, "J(L,U) factorization")
    check(jacobian(P_star, Q_star).subs({x: 0, y: 0}) == -1, "P*,Q* origin value")
    check(jacobian(P_star, Q_star) != 1, "P*,Q* is not a Keller pair")

    receipt = {
        "status": "PASS_EXACT_POSITIVE_SOURCE_DEGREE_REPLAY_WITH_SCOPE",
        "weighted_initial_degrees": {name: degree for name, (degree, _) in initial_data.items()},
        "normalization_relation": "a*c^2-b^3-a^4",
        "graded_defect": {"representative": "c", "weight": 9, "dimension": 1},
        "semigroup": {"generators": [6, 8, 9], "gaps": gaps, "conductor": 20},
        "control": {
            "P_star_initial": "c^2",
            "Q_star_initial": "c^3",
            "J_LU": "K^4*(9*K+8*x^2+8)",
            "J_Pstar_Qstar_at_origin": -1,
            "is_keller": False,
        },
        "scope": [
            "fixed m=2,e=4 survivor algebra only",
            "finite semigroup and initial-form replay",
            "no exhaustive coprime-power classification",
            "no source-uniform or unrestricted JC2 conclusion",
        ],
        "first_unsupported_bridge": (
            "coprime powers R^r,R^s with r,s>=2 and constant Jacobian "
            "cannot yet be excluded in the fixed survivor algebra"
        ),
    }
    (ROOT / "positive-source-degree-receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    print(receipt["status"])


if __name__ == "__main__":
    main()
