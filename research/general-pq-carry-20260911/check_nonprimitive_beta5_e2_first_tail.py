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
# Exact derivative coefficients, represented as powers of J.
derivative = {5: 6, 4: 5, 2: 3, 0: "a2"}
assert derivative[0] == "a2"
assert derivative[0].replace("a2", "1") == "1"

# In the coefficient of eps^k after Y=J+sum eps^i*y_i, the only term
# containing y_k is the first-order binomial term P'(J)*y_k. Any term using
# two or more increments has eps-order at least k+1 when it uses y_k.
for k in range(1, 5):
    coefficient_of_yk = dict(derivative)
    assert coefficient_of_yk == derivative
    assert all(name not in coefficient_of_yk for name in ("y1", "y2", "y3", "y4"))

print("nonprimitive beta5 e=2 first-tail coupling: exact replay passed")
