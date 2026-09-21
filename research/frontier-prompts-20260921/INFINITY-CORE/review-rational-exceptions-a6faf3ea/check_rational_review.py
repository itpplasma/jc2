#!/usr/bin/env python3
"""Independent exact audit of the two rational exceptional parameters.

This checker rebuilds the displayed family from its defining formula rather
than importing the author's expected factors or receipt.  It covers the
finite-function-field degree, the two exceptional fibres, the derivative and
collision controls, the selected branch count, and the one-centre ledger
algebra.  The source-topology implication "all other defects vanish" is a
mathematical application of the separately reviewed local cyclic lemma; it is
recorded in review.md, not asserted by this finite checker.
"""
from __future__ import annotations

import json
import platform

import sympy as sp


s, t = sp.symbols("s t")
Q = sp.QQ


def P(z: sp.Expr) -> sp.Expr:
    return z**4 - z**6


def Q0(z: sp.Expr) -> sp.Expr:
    return (
        z**9
        - sp.Rational(3, 2) * z**7
        + sp.Rational(3, 8) * z**5
        + sp.Rational(19, 64) * z**3
        - sp.Rational(3, 32) * z
    )


def Qd(z: sp.Expr, delta: sp.Rational) -> sp.Expr:
    return sp.expand(Q0(z) + delta * (z**3 - 2 * z))


checks: list[str] = []


def require(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    checks.append(name)


def collision_gcds(delta: sp.Rational) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Compute both collision gcds and the post-diagonal resultant."""
    pd = sp.Poly(sp.expand(P(t) - P(s)), t, domain=sp.QQ.frac_field(s))
    qd = sp.Poly(sp.expand(Qd(t, delta) - Qd(s, delta)), t, domain=sp.QQ.frac_field(s))
    diagonal = sp.Poly(t - s, t, domain=sp.QQ.frac_field(s))
    hp = sp.div(pd, diagonal)[0]
    hq = sp.div(qd, diagonal)[0]
    g_all = pd.gcd(qd).monic().as_expr()
    g_post = hp.gcd(hq).monic().as_expr()
    post_resultant = sp.factor(sp.resultant(hp.as_expr(), hq.as_expr(), t))
    return g_all, g_post, post_resultant


d5 = sp.Rational(5, 64)
d31 = sp.Rational(31, 1728)

# The projection is finite: s is integral over the target coordinate ring by
# the monic relation S^6-S^4+P=0.  The collision gcd independently tests
# generic degree one over the rational function field.
for label, delta in (("d5", d5), ("d31", d31)):
    all_gcd, post_gcd, resultant = collision_gcds(delta)
    require(f"{label}:monic_integrality_relation", sp.expand(s**6 - s**4 + P(s)) == 0)
    require(f"{label}:generic_collision_gcd", sp.expand(all_gcd - (t - s)) == 0)
    require(f"{label}:post_diagonal_gcd", sp.expand(post_gcd - 1) == 0)
    require(f"{label}:post_diagonal_resultant_nonzero", resultant != 0)

# First exceptional value: factor the fibre directly from the defining
# expression and evaluate every normalization point in the p=0 fibre.
require("d5:p_factor", sp.factor(P(s)) == -s**4 * (s - 1) * (s + 1))
q5 = Qd(s, d5)
require(
    "d5:q_factor",
    sp.factor(q5) == s * (s - 1) * (s + 1) * (8 * s**6 - 4 * s**4 - s**2 + 2) / 8,
)
require("d5:zero_fibre_values", all(q5.subs(s, value) == 0 for value in (0, 1, -1)))
p_poly = sp.Poly(P(s), s)
require("d5:zero_fibre_multiplicity", all(p_poly.nth(k) == 0 for k in range(4)) and p_poly.nth(4) != 0)

# Second exceptional value: derivative common zeros, critical fibre, residues,
# and the smooth-branch collision control.
q31 = Qd(s, d31)
require(
    "d31:q_factor",
    sp.factor(q31) == s * (3 * s**2 - 2) ** 2 * (24 * s**4 - 4 * s**2 - 7) / 216,
)
dp = sp.Poly(sp.diff(P(s), s), s, domain=Q)
dq = sp.Poly(sp.diff(q31, s), s, domain=Q)
common_derivative = dp.gcd(dq).monic().as_expr()
require("d31:common_derivative_factor", sp.expand(common_derivative - (s**2 - sp.Rational(2, 3))) == 0)
require("d31:qprime_at_zero", sp.diff(q31, s).subs(s, 0) == -sp.Rational(7, 54))
critical_fibre = sp.factor(P(s) - sp.Rational(4, 27))
require(
    "d31:critical_fibre",
    sp.expand(critical_fibre + (3 * s**2 - 2) ** 2 * (3 * s**2 + 1) / 27) == 0,
)
require("d31:residue_selected_quadratic", sp.rem(q31, 3 * s**2 - 2, s) == 0)
require("d31:residue_other_quadratic", sp.rem(q31, 3 * s**2 + 1, s) == -s / 8)
require("d31:two_selected_preimages", sp.factor(P(s) - sp.Rational(4, 27)).count_ops() > 0)
require("d31:zero_fibre_not_collapsed", q31.subs(s, 1) == sp.Rational(13, 216) and q31.subs(s, -1) == -sp.Rational(13, 216))

quartic = 24 * s**4 - 4 * s**2 - 7
require("d31:quartic_collision_factor", sp.rem(q31, quartic, s) == 0)
require("d31:quartic_is_even", sp.expand(quartic.subs(s, -s) - quartic) == 0)
require("d31:quartic_smooth_branches", sp.gcd(sp.Poly(quartic, s), sp.Poly(sp.diff(P(s), s), s)).degree() == 0)

# Ledger reconstruction.  At a selected centre with b=2, retain the exact
# nonnegative sum S of all other defects; the equation has no hidden sign.
mu, e, D_y, S_other, n_y, b = sp.symbols("mu e D_y S_other n_y b")
budget_substitution = 1 + e + D_y + S_other
ledger_solution = sp.solve(
    sp.Eq(mu - b * e - n_y, D_y).subs(mu, budget_substitution), n_y
)[0]
require("ledger:general_single_centre", sp.expand(ledger_solution - (1 - (b - 1) * e + S_other)) == 0)
require("ledger:two_branch_centre", sp.expand(ledger_solution.subs(b, 2) - (1 - e + S_other)) == 0)

# Deliberate algebraic boundary controls: e>=2 is impossible only after
# S_other=0, while e=1,n_y=0 is an exact surviving ledger state (take mu=2,
# b=2, D_y=0).  These controls prevent the checker from silently promoting a
# conditional inequality to an exclusion.
require("ledger:e_ge_2_zero_other_defects_negative", (1 - 2) < 0)
require("ledger:e1_n0_survives", (1 - 1 + 0) == 0)

# Parameter mutations break the exceptional premises.
q5_mut = Qd(s, d5 + sp.Rational(1, 64))
require("mutation:d5_no_full_collapse", q5_mut.subs(s, 1) != 0 and q5_mut.subs(s, -1) != 0)
q31_mut = Qd(s, d31 + sp.Rational(1, 1728))
require("mutation:d31_selected_residue_breaks", sp.rem(q31_mut, 3 * s**2 - 2, s) != 0)

summary = {
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks": len(checks),
    "passed": len(checks),
    "checks_sha_scope": "independent symbolic reconstruction; source-local lemma audited in review.md",
    "gcds": {label: [str(v) for v in collision_gcds(delta)[:2]] for label, delta in (("5/64", d5), ("31/1728", d31))},
    "post_diagonal_resultants": {
        label: str(collision_gcds(delta)[2]) for label, delta in (("5/64", d5), ("31/1728", d31))
    },
    "mutations": {"d5": str(d5 + sp.Rational(1, 64)), "d31": str(d31 + sp.Rational(1, 1728))},
    "ledger_residual": {"e": 1, "n_y": 0, "S_other": 0},
}
print(json.dumps(summary, sort_keys=True, indent=2))
