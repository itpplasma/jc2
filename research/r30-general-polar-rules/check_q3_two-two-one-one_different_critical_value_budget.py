#!/usr/bin/env python3
"""Arithmetic oracle for the reviewed K0 != K1 q=3 budget bridge.

The compactification facts and literal packet hypotheses are inherited from
the independently reviewed note 22.  This checker verifies the new numerical
implication without silently treating it as a generic closure.
"""
from __future__ import annotations

from fractions import Fraction


ARITHMETIC_GENUS = (4 - 1) * (6 - 1)
CORNER_DELTA = 6
COMPONENT_BOUND = 2
AWAY_CAPACITY = ARITHMETIC_GENUS + COMPONENT_BOUND - 1 - CORNER_DELTA
assert ARITHMETIC_GENUS == 15
assert AWAY_CAPACITY == 10


def branch_delta(contact: int) -> int:
    """Delta of Y^2+s^contact for the relevant finite branch."""
    assert contact >= 6
    return contact // 2


# K0 != K1 supplies an additional Y^2+unit*s^4 singularity on the other
# marked branch of the fiber, hence the extra delta two.
for contact in range(6, 25):
    if branch_delta(contact) + 2 <= AWAY_CAPACITY:
        assert contact <= 17

legal_pairs = [
    (i0, i1) for i0 in range(6, 25) for i1 in range(6, 25)
    if i0 + i1 == 24
]
assert (6, 18) in legal_pairs and (18, 6) in legal_pairs
bounded_pairs = [
    (i0, i1) for i0, i1 in legal_pairs
    if i0 <= 17 and i1 <= 17
]
assert bounded_pairs
assert min(i0 for i0, _ in bounded_pairs) >= 7
assert min(i1 for _, i1 in bounded_pairs) >= 7
assert all(max(i0, i1) >= 12 for i0, i1 in bounded_pairs)

# Contact >= 7 makes the sixth nonresonant coefficient vanish; contact >= 12
# makes the seventh vanish as well.  This is a necessity filter only.
assert all(i0 >= 7 and i1 >= 7 for i0, i1 in bounded_pairs)
assert all((i0 >= 12 or i1 >= 12) for i0, i1 in bounded_pairs)

# Keep the critical-value distinction explicit rather than replacing it with
# an unlabelled sum of local contacts.
K0, K1 = Fraction(0), Fraction(1)
assert K0 != K1
assert 4 // 2 + 2 == 4

print("PASS R30 q3 [2,2,1,1] K0!=K1 budget bridge")
print("compactified fiber: genus 15, corner delta 6, away capacity 10")
print("distinct-value companion branch: Y^2+unit*s^4, delta 2")
print("budget implication: I0,I1 >= 7 and at least one contact >= 12")
print("scope: fixed packet-13 bridge only; generic S!=1 closure remains OPEN")
