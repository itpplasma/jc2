#!/usr/bin/env python3
"""Exact algebra oracle for the two rational exceptional parameters.

This is a scoped checker for the displayed polynomial family.  It does not
encode any source topology, Keller map, or universal coverage assertion.
The two final tests deliberately mutate the parameter, so the checker is not
only replaying its positive expected values.
"""
from __future__ import annotations

import json
import platform
import sys
from typing import Callable

import sympy as sp


s, T = sp.symbols("s T")
Q = sp.QQ


def p(z: sp.Expr) -> sp.Expr:
    return z**4 - z**6


def q0(z: sp.Expr) -> sp.Expr:
    return (
        z**9
        - sp.Rational(3, 2) * z**7
        + sp.Rational(3, 8) * z**5
        + sp.Rational(19, 64) * z**3
        - sp.Rational(3, 32) * z
    )


def q_delta(z: sp.Expr, delta: sp.Rational) -> sp.Expr:
    return sp.expand(q0(z) + delta * (z**3 - 2 * z))


def eq(lhs: sp.Expr, rhs: sp.Expr) -> bool:
    return sp.expand(lhs - rhs) == 0


def field_gcd(delta: sp.Rational) -> tuple[sp.Poly, sp.Poly]:
    """Return the original and post-diagonal collision gcds over Q(s)."""
    pdiff = sp.expand(p(T) - p(s))
    qdiff = sp.expand(q_delta(T, delta) - q_delta(s, delta))
    hp, prem = sp.div(pdiff, T - s, T)
    hq, qrem = sp.div(qdiff, T - s, T)
    assert eq(prem, 0) and eq(qrem, 0)
    field = Q.frac_field(s)
    original = sp.Poly(pdiff, T, domain=field).gcd(sp.Poly(qdiff, T, domain=field)).monic()
    post_diagonal = sp.Poly(hp, T, domain=field).gcd(sp.Poly(hq, T, domain=field)).monic()
    return original, post_diagonal


def resultants(delta: sp.Rational) -> sp.Expr:
    pdiff = sp.expand(p(T) - p(s))
    qdiff = sp.expand(q_delta(T, delta) - q_delta(s, delta))
    hp = sp.div(pdiff, T - s, T)[0]
    hq = sp.div(qdiff, T - s, T)[0]
    return sp.factor(sp.resultant(hp, hq, T))


checks: list[tuple[str, bool]] = []


def check(name: str, condition: bool) -> None:
    checks.append((name, bool(condition)))
    if not condition:
        raise AssertionError(name)


d5 = sp.Rational(5, 64)
d31 = sp.Rational(31, 1728)

q5 = q_delta(s, d5)
q31 = q_delta(s, d31)

# The p=0 fibre and its exact collapse at d=5/64.
check("p_factor", eq(p(s), -s**4 * (s - 1) * (s + 1)))
q5_expected = s * (s - 1) * (s + 1) * (8 * s**6 - 4 * s**4 - s**2 + 2) / 8
check("q5_factor", eq(q5, q5_expected))
check("q5_p0_at_zero", q5.subs(s, 0) == 0)
check("q5_p0_at_plus_one", q5.subs(s, 1) == 0)
check("q5_p0_at_minus_one", q5.subs(s, -1) == 0)

# The independent function-field test: gcd_T is T-s, not a higher-degree
# collision factor.  The resultant is also recorded as a second exact
# witness that the post-(T-s) gcd is nonzero over Q(s).
for label, delta in (("d5", d5), ("d31", d31)):
    original_gcd, post_diagonal_gcd = field_gcd(delta)
    check(f"{label}_function_field_gcd", eq(original_gcd.as_expr(), T - s))
    check(f"{label}_postdiagonal_gcd", eq(post_diagonal_gcd.as_expr(), 1))
    check(f"{label}_postdiagonal_resultant_nonzero", resultants(delta) != 0)

# The d=31/1728 intrinsic-singularity calculation.
q31_expected = s * (3 * s**2 - 2) ** 2 * (24 * s**4 - 4 * s**2 - 7) / 216
check("q31_factor", eq(q31, q31_expected))
dp = sp.diff(p(s), s)
dq31 = sp.diff(q31, s)
g_der = sp.Poly(dp, s, domain=Q).gcd(sp.Poly(dq31, s, domain=Q)).monic()
check("common_derivative_factor", eq(g_der.as_expr(), s**2 - sp.Rational(2, 3)))
check("q31_residue_mod_3s2_minus_2", sp.rem(q31, 3 * s**2 - 2, s) == 0)
check("q31_residue_mod_3s2_plus_1", sp.rem(q31, 3 * s**2 + 1, s) == -s / 8)
check("q31_prime_at_zero", dq31.subs(s, 0) == -sp.Rational(7, 54))
pc = sp.factor(p(s) - sp.Rational(4, 27))
check(
    "p_critical_fibre_factor",
    eq(pc, -(3 * s**2 - 2) ** 2 * (3 * s**2 + 1) / 27),
)
check("q31_at_plus_sqrt_two_thirds", sp.rem(q31, 3 * s**2 - 2, s) == 0)
check("q31_p0_plus_one", q31.subs(s, 1) == sp.Rational(13, 216))
check("q31_p0_minus_one", q31.subs(s, -1) == -sp.Rational(13, 216))

# Deliberate boundary mutations.  They must break the exact exceptional
# properties: the first destroys the full p=0 collapse; the second separates
# the two singular preimages from the common point (4/27,0).
d5_mut = d5 + sp.Rational(1, 64)
q5_mut = q_delta(s, d5_mut)
check("mutation_d5_breaks_full_collapse", q5_mut.subs(s, 1) != 0)
check("mutation_d5_breaks_minus_collapse", q5_mut.subs(s, -1) != 0)

d31_mut = d31 + sp.Rational(1, 1728)
q31_mut = q_delta(s, d31_mut)
check(
    "mutation_d31_breaks_selected_residue",
    sp.rem(q31_mut, 3 * s**2 - 2, s) != 0,
)
check("mutation_d31_changes_qprime_zero", sp.diff(q31_mut, s).subs(s, 0) != -sp.Rational(7, 54))


summary = {
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks": len(checks),
    "passed": sum(ok for _, ok in checks),
    "function_field_gcds": {
        "5/64": [str(g.as_expr()) for g in field_gcd(d5)],
        "31/1728": [str(g.as_expr()) for g in field_gcd(d31)],
    },
    "resultant_d5": str(resultants(d5)),
    "resultant_d31": str(resultants(d31)),
    "mutations": {"d5": str(d5_mut), "d31": str(d31_mut)},
}
print(json.dumps(summary, sort_keys=True, indent=2))
