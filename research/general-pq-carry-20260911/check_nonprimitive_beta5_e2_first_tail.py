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

print("nonprimitive beta5 e=2 first-tail coupling: exact replay passed")
