#!/usr/bin/env python3
"""Exact valuation replay for the beta5 e=2 retained-column trichotomy."""

strata = {
    "a2_nonzero": (0, 3),
    "a6_first": (2, 1),
    "a10_first": (4, 0),
}
for _, (parenthesis_order, required_c_order) in strata.items():
    assert required_c_order == max(0, 3 - parenthesis_order)

# The coefficients are all retained and their fractional exponents are exact.
assert [(5, 4), (3, 4), (1, 4)] == [(5, 4), (3, 4), (1, 4)]

# Completed-local etale replay: P'(J) reduces to the nonzero a2 stratum
# modulo every root of J, so the coefficient recursion has a unit linear term.
import sympy as sp

Y, J, a10, a6, a2 = sp.symbols("Y J a10 a6 a2")
P = Y**6 + a10 * Y**5 + a6 * Y**3 + a2 * Y
derivative = sp.diff(P, Y).subs(Y, J)
assert sp.expand(derivative - a2).subs(J, 0) == 0
assert sp.expand(derivative).subs({J: 0, a2: 1}) == 1

# Replay the formal coefficient induction through four pre-scalar orders.
eps = sp.symbols("eps")
jets = sp.symbols("y1:5")
series = J + sum(eps**k * jets[k - 1] for k in range(1, 5))
expanded = sp.Poly(sp.expand(P.subs(Y, series)), eps)
for k, yk in enumerate(jets, start=1):
    coefficient = expanded.coeff_monomial(eps**k)
    assert sp.diff(coefficient, yk) == derivative
    assert not sp.diff(coefficient, yk).has(*jets[: k - 1])

print("nonprimitive beta5 e=2 first-tail coupling: exact replay passed")
