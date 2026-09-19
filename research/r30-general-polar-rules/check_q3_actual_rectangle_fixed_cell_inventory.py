#!/usr/bin/env python3
"""Exact combinatorial inventory oracle for note 102.

This checker does not certify the fixed-cell mathematics or the source bridge.
It independently verifies that the eleven partitions of six are all present,
that the reviewed evidence classes remain nine INDEPENDENT-PASS and two
CONDITIONAL, and that the odd actual-scale arithmetic is the stated one.
"""
from __future__ import annotations

from math import gcd


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def integer_partitions(total: int, largest: int | None = None):
    if total == 0:
        yield ()
        return
    if largest is None or largest > total:
        largest = total
    for first in range(largest, 0, -1):
        for tail in integer_partitions(total - first, first):
            yield (first,) + tail


PARTITION_STATUS = {
    (1, 1, 1, 1, 1, 1): "CONDITIONAL",
    (6,): "INDEPENDENT-PASS",
    (5, 1): "INDEPENDENT-PASS",
    (4, 2): "INDEPENDENT-PASS",
    (4, 1, 1): "INDEPENDENT-PASS",
    (3, 3): "INDEPENDENT-PASS",
    (3, 2, 1): "INDEPENDENT-PASS",
    (3, 1, 1, 1): "INDEPENDENT-PASS",
    (2, 2, 2): "INDEPENDENT-PASS",
    (2, 2, 1, 1): "INDEPENDENT-PASS",
    (2, 1, 1, 1, 1): "CONDITIONAL",
}


def check_partition_inventory():
    generated = set(integer_partitions(6))
    declared = set(PARTITION_STATUS)
    require(generated == declared, "declared rows are not all partitions of six")
    require(len(declared) == 11, "partition count")
    require(all(sum(partition) == 6 for partition in declared),
            "partition sum")
    independent = sum(
        status == "INDEPENDENT-PASS"
        for status in PARTITION_STATUS.values()
    )
    conditional = sum(
        status == "CONDITIONAL"
        for status in PARTITION_STATUS.values()
    )
    require(independent == 9, "independent partition count")
    require(conditional == 2, "conditional partition count")


def check_actual_odd_scale_gate():
    # H2 is the actual rectangle output of notes 100/101 plus the explicitly
    # supplied odd representative. The gcd check is only an arithmetic gate.
    for s in range(1, 81, 2):
        n, e = 2 * s, 3 * s
        require(n % 2 == 0 and e % 3 == 0, "actual rectangle exponents")
        require(gcd(10, 5 * s) == 5, "odd r=2 gcd gate")
        require(n + e == 5 * s, "actual total degree")
    for s in range(2, 81, 2):
        require(gcd(10, 5 * s) == 10, "even boundary")


def check_evidence_classes_are_not_promoted():
    require(PARTITION_STATUS[(1, 1, 1, 1, 1, 1)] == "CONDITIONAL",
            "squarefree row must remain conditional")
    require(PARTITION_STATUS[(2, 1, 1, 1, 1)] == "CONDITIONAL",
            "fiber/delta row must remain conditional")


def main():
    check_partition_inventory()
    print("PASS all eleven partitions of six are enumerated exactly")
    check_actual_odd_scale_gate()
    print("PASS odd actual rectangle arithmetic and gcd boundary")
    check_evidence_classes_are_not_promoted()
    print("PASS conditional squarefree/delta rows remain conditional")
    print("scope: inventory arithmetic only; no source bridge or partition proof")


if __name__ == "__main__":
    main()
