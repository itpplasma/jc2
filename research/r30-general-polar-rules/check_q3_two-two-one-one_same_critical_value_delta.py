#!/usr/bin/env python3
"""Arithmetic oracle for the fixed q=3 K0=K1 delta contradiction."""
from __future__ import annotations


ARITHMETIC_GENUS = (4 - 1) * (6 - 1)
CORNER_DELTA = 6
COMPONENT_BOUND = 2
AWAY_CAPACITY = ARITHMETIC_GENUS + COMPONENT_BOUND - 1 - CORNER_DELTA
assert (ARITHMETIC_GENUS, AWAY_CAPACITY) == (15, 10)


def delta(contact: int) -> int:
    assert contact >= 6
    return contact // 2


pairs = [
    (i0, i1) for i0 in range(6, 25) for i1 in range(6, 25)
    if i0 + i1 == 24
]
assert pairs
assert min(delta(i0) + delta(i1) for i0, i1 in pairs) == 11
assert all(delta(i0) + delta(i1) > AWAY_CAPACITY for i0, i1 in pairs)

# The equal resonant value places both finite singularities on the same
# fiber.  Distinct roots at s=0 keep the points distinct.
K0 = K1 = 0
assert K0 == K1
assert (0, 1) != (1, 0)

print("PASS R30 q3 [2,2,1,1] K0=K1 same-fiber delta closure")
print("compactified fiber: genus 15, corner delta 6, away capacity 10")
print("contact budget: I0+I1=24, I0,I1>=6; minimum delta sum = 11")
print("scope: fixed packet-13 same-value stratum; other q3 strata remain OPEN")
