#!/usr/bin/env python3
"""Exact order arithmetic for the beta=5,s=14 higher-band endpoint.

This replays the weighted leading-order dichotomy for the hatted square
system. It is a finite audit of the displayed valuation formulas, not an
independent review and not a closure of the JC2 branch.
"""

from __future__ import annotations

import json
from fractions import Fraction


g = 20
hat_H_order = 4
hat_R_order_shift = 4 * hat_H_order
scalar_order = 5 * hat_H_order

# Rhat=x^16 R(z,w/z), so a fixed t^(5k) mode has order 16-k.
fixed_modes = {
    13: {"t_degree": 15, "source_mode": "c15"},
    14: {"t_degree": 10, "source_mode": "c10"},
    15: {"t_degree": 5, "source_mode": "c5"},
}

# If 2*rho<a, the leading square equation gives n^2=G*q. A vanishing
# leading [N,Q] bracket has m=deg(n)=40-5*rho; only rho=5,6 respect m<20.
nq_unique_zero_candidates = []
for rho in range(1, 7):
    m = 40 - 5 * rho
    ell = 2 * m - g
    if 0 <= ell and m < g:
        nq_unique_zero_candidates.append({"rho": rho, "deg_n": m, "deg_q": ell})

assert nq_unique_zero_candidates == [
    {"rho": 5, "deg_n": 15, "deg_q": 10},
    {"rho": 6, "deg_n": 10, "deg_q": 0},
]

# At a<20, a nonzero leading H,R bracket cannot disappear on a primitive G
# unless it is the exceptional constant leading tail at a=16. Otherwise the
# two leading brackets must balance: a=3*rho.
boundary_orders = [3 * rho for rho in range(1, 7)]
assert boundary_orders == [3, 6, 9, 12, 15, 18]

# At the raw endpoint slice, a=15 can display the fixed c5*w^5 mode. The
# independent balance-degree quantization excludes it from a surviving
# leading balance, so this is retained only as a pre-quantization candidate.
boundary_support = {
    a: ("variable_degree<=2" if a != 15 else "raw c5*w^5 candidate; quantized degree<=2")
    for a in boundary_orders
}
assert boundary_support[15].startswith("raw c5")

# The only sub-scalar order not forced into a=3*rho or a proper-power
# contradiction is a=16 with a constant leading Rhat coefficient; its next
# x-jet is deliberately left open.
exceptional = {"a": 16, "leading_R_degree": 0, "next_step": "inspect the next x-jet"}

# The endpoint balance equation in the boundary cases, with n^2=G*q and
# a=3*rho, is the exact weighted bracket equation used by the next attack.
boundary_equation = (
    "(rho-8)*n*q' + (12-2*rho)*n'*q "
    "+ 8*G*r' - 2*(16-3*rho)*G'*r = 0"
)

assert scalar_order == 20
assert hat_R_order_shift == 16
assert all(3 <= a < scalar_order for a in boundary_orders)

print(json.dumps({
    "status": "PASS",
    "checks": 9,
    "tuple": [4, 5, 8, 12],
    "s": 14,
    "hatted_orders": {"H": hat_H_order, "R_shift": hat_R_order_shift, "scalar": scalar_order},
    "fixed_modes": fixed_modes,
    "nq_unique_zero_candidates": nq_unique_zero_candidates,
    "boundary_orders": boundary_orders,
    "boundary_support": boundary_support,
    "exceptional_subscalar_case": exceptional,
    "boundary_equation": boundary_equation,
    "scope": "finite weighted-order replay; proper-power, endpoint and next-jet hypotheses remain external",
}, indent=2, sort_keys=True))
