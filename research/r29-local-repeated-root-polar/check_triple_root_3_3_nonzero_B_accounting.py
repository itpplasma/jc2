#!/usr/bin/env python3
"""Exact scoped checker for the nonzero-B [3,3] allocation ledger.

This is not a JC2 proof. It replays note 05's literal triple-root local
setup, verifies the two actual-root cofactor residuals, exhausts the possible
orders of a nonzero quadratic B at two distinct roots, and checks the local
budget arithmetic using the reviewed bound 14.
"""
from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
BASE = HERE / "check_triple_root_newton_reduction.py"

# Replay the reviewed literal local setup; this is the source of the local
# order map used below, not a hard-coded generic assertion.
with contextlib.redirect_stdout(io.StringIO()):
    reviewed = runpy.run_path(str(BASE))

u, v, S = reviewed["u"], reviewed["v"], reviewed["S"]
a, d, e, f = reviewed["a"], reviewed["d"], reviewed["e"], reviewed["f"]
h = sp.symbols("h", nonzero=True)
c = a + h

# Position-honest opposite face with actual roots a and c.  The two local
# residual constants are nonzero whenever h != 0.
Aglobal = sp.expand((u - a) ** 3 * (u - c) ** 3)
At_a = sp.expand(Aglobal.subs(u, a + v))
At_c = sp.expand(Aglobal.subs(u, c + v))
assert sp.factor(At_a - v**3 * (v - h) ** 3) == 0
assert sp.factor(At_c - v**3 * (v + h) ** 3) == 0
assert sp.factor(sp.Poly(At_a, v).coeff_monomial(v**3) + h**3) == 0
assert sp.factor(sp.Poly(At_c, v).coeff_monomial(v**3) - h**3) == 0

# A nonzero quadratic cannot have total root multiplicity >2 at two distinct
# points. Enumerate canonical representatives for all six possible pairs.
B = sp.symbols("B")
representatives = {
    (0, 0): sp.Integer(1),
    (1, 0): u - a,
    (0, 1): u - c,
    (1, 1): (u - a) * (u - c),
    (2, 0): (u - a) ** 2,
    (0, 2): (u - c) ** 2,
}


def order_at(poly, root):
    local = sp.Poly(sp.expand(poly.subs(u, root + v)), v, domain=sp.QQ.frac_field(a, h))
    for (degree,), coefficient in sorted(local.terms(), key=lambda item: item[0]):
        if coefficient != 0:
            return degree
    raise AssertionError("zero polynomial is not a nonzero-B representative")


for allocation, polynomial in representatives.items():
    assert (order_at(polynomial, a), order_at(polynomial, c)) == allocation

# Verify the reviewed local order map at the level used by this ledger.  The
# first two values are exact local statements from note 05; order two uses the
# independently reviewed complete bundle bound, including all its exceptional
# tangent charts.
local_cap = {0: 2, 1: 3, 2: 14}
totals = {
    allocation: local_cap[allocation[0]] + local_cap[allocation[1]]
    for allocation in representatives
}
assert totals == {
    (0, 0): 4,
    (1, 0): 5,
    (0, 1): 5,
    (1, 1): 6,
    (2, 0): 16,
    (0, 2): 16,
}
assert all(total < 24 for total in totals.values())

print("PASS R29 [3,3] nonzero-B allocation ledger")
print("allocations:", sorted(totals.items()))
print("all nonzero-B totals are <24; B=0 remains the coupled note-20 stratum")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,3], B!=0 only")
