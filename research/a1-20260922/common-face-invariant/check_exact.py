#!/usr/bin/env python3
"""Exact behavioral checks for the common-face norm countercontrol.

No imports from other project checkers. All arithmetic is over QQ, or its
explicit Laurent extension in u. This script does not certify the all-r
proof, the geometric source admission, or the normality argument.
"""

import sympy as sp


def is_zero(expression):
    return sp.cancel(expression) == 0


def jacobian(first, second, first_variable, second_variable):
    return (
        sp.diff(first, first_variable) * sp.diff(second, second_variable)
        - sp.diff(first, second_variable) * sp.diff(second, first_variable)
    )


u, c, z, target, s, t = sp.symbols("u c z target s t")
checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# Begin with the original source functions, independently of a chart formula.
g_source = s**3 * t + s
p_source = g_source**2 + t
q_source = -g_source**3
j_source = sp.factor(jacobian(p_source, q_source, s, t))
check(
    is_zero(j_source - 3 * g_source**2 * (3 * s**2 * t + 1)),
    "source Jacobian formula",
)
check(bool(j_source.free_symbols), "control must be non-Keller")
check(j_source != 0, "control must be generically finite")

source_substitution = {s: u**-1 - z + u**2, t: z - u**2}
a_bar = sp.expand(p_source.subs(source_substitution, simultaneous=True))
b_bar = sp.expand(q_source.subs(source_substitution, simultaneous=True))
a_chart = sp.expand(a_bar.subs(z, u**3 * c))
b_chart = sp.expand(b_bar.subs(z, u**3 * c))
check(sp.Poly(a_chart, c, u).total_degree() >= 0, "polynomial A chart")
check(sp.Poly(b_chart, c, u).total_degree() >= 0, "polynomial B chart")
check(sp.degree(a_chart, c) == 8, "first chart degree")
check(sp.degree(b_chart, c) == 12, "second chart degree")
check(sp.Poly(a_chart, c).LC() == u**24, "first leading coefficient")
check(sp.Poly(b_chart, c).LC() == u**36, "second leading coefficient")

h_bar = z * (z - u**-1) ** 3
h_chart = c * (u**4 * c - 1) ** 3
check(is_zero(h_bar.subs(z, u**3 * c) - h_chart), "common-face pullback")
a_zero = sp.expand(a_bar.subs(z, 0))
a_other = sp.expand(a_bar.subs(z, u**-1))
check(
    is_zero(a_zero - ((-u**8 - 3 * u**5 - 2 * u**2) ** 2 - u**2)),
    "zero-root evaluation from original source",
)
check(
    is_zero(a_other - ((-u**8 + u**5 + u**2) ** 2 + u**-1 - u**2)),
    "other-root evaluation from original source",
)
e_zero = sp.expand(
    j_source.subs(source_substitution, simultaneous=True).subs(z, 0)
)
check(
    is_zero(jacobian(a_bar, b_bar, z, u).subs(z, 0) - u**-2 * e_zero),
    "Jacobian restriction on the zero-root factor",
)
check(
    sp.Poly(e_zero, u).degree() > 0 and e_zero.subs(u, 0) == 0,
    "reject Laurent-unit congruence by actual face restriction",
)

# Compare two independently implemented eliminations: symbolic resultant and
# direct restrictions to the exact source curves, with their multiplicities.
norm_product = (a_zero - target) * (a_other - target) ** 3
norm_resultant = sp.resultant(h_bar, a_bar - target, z)
check(is_zero(norm_resultant - norm_product), "full repeated-factor norm")
f = sp.Poly((a_zero - target) * sp.expand(u * (a_other - target)) ** 3, u)
check(f.degree() == 67, "cleared norm degree")
check(f.LC() == 1, "cleared norm is monic in u")
check(sp.Poly(f.as_expr(), u, target).total_degree() >= 0, "no denominators")

# Direct exact polynomial division tests the asserted quotient behavior,
# rather than checking that a stored formula matches a patch or receipt.
ring = sp.QQ[u]
first = sp.Poly(a_zero - a_chart, c, domain=ring)
second = sp.Poly(sp.expand(u * (a_other - a_chart)), c, domain=ring)
k_zero, remainder_zero = sp.div(first, sp.Poly(c, c, domain=ring))
k_other, remainder_other = sp.div(
    second, sp.Poly(u**4 * c - 1, c, domain=ring)
)
check(remainder_zero.is_zero, "first chart divisor")
check(remainder_other.is_zero, "triple chart divisor")
check(k_zero.domain == ring and k_other.domain == ring, "polynomial quotients")
check(
    is_zero(first.as_expr() - c * k_zero.as_expr()),
    "first factor identity",
)
check(
    is_zero(second.as_expr() - (u**4 * c - 1) * k_other.as_expr()),
    "second factor identity",
)

# The retained-line pole is visible on a transverse source specialization.
v = sp.symbols("v")
check((1 / (s + t)).subs({s: v, t: 0}) == 1 / v, "retained reciprocal pole")
check(sp.denom(sp.cancel(1 / (s + t))) == s + t, "nonpolynomial reciprocal")

# Deliberate target mutation: the frozen monic equation no longer even
# vanishes on the zero-root component, so divisibility must be rejected.
mutated_restriction = f.as_expr().subs(target, a_zero + 1)
check(not is_zero(mutated_restriction), "reject A+1 in frozen face identity")

# Reviewed positive control distinguishes a global identity from (1)-(3).
h_positive = u**2 * c + 1
a_positive = h_positive**4 + u
b_positive = a_positive**2 + h_positive
check(
    is_zero(u - (a_positive - (b_positive - a_positive**2) ** 4)),
    "positive global polynomial identity for u",
)
check(
    is_zero(jacobian(a_positive, b_positive, c, u) + u**2),
    "positive control exact Jacobian",
)
print(
    f"PASS-EXACT-COMMON-FACE-NORM; SymPy {sp.__version__}; "
    f"{checks} checks; degree 67; all-thickening scope proved in prose"
)
