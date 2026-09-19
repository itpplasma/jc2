#!/usr/bin/env python3
"""Exact arithmetic consumer of supplied normalized SOURCE boundary data.

This does not construct a normalization and does not certify that supplied
numbers come from a polynomial P. Conclusions are conditional on that geometric
provenance, on the stated genus, and on inclusion of ALL boundary branches.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from typing import Sequence


@dataclass(frozen=True)
class BoundaryPlace:
    name: str
    eta_order: int
    residue_degree: int = 1
    finite_value_group: str | None = None


def _integer(n: int) -> bool:
    return isinstance(n, int) and not isinstance(n, bool)


def from_projective_valuations(degree: int,
                              records: Sequence[tuple[str, int, int, int]]
                              ) -> list[BoundaryPlace]:
    """Records are (name, ord(sigma), ord(f_X), residue-field degree).

    They must be on f=P-p, NOT on f_X=0 or on a polar resultant. Completeness
    is checked arithmetically via intersection with the infinity line, but
    that check alone is NOT a proof of their geometric provenance.
    """
    if not _integer(degree) or degree < 2:
        raise ValueError("This projective formula requires source degree >=2")
    for _, n, d, r in records:
        if not all(_integer(v) for v in (n, d, r)) or n <= 0 or d < 0 or r <= 0:
            raise ValueError("Invalid normalized valuation record")
    if sum(n*r for _, n, _, r in records) != degree:
        raise ValueError("Boundary multiplicities do not sum to source degree")
    if sum(d*r for _, _, d, r in records) > degree*(degree-1):
        raise ValueError("Boundary polar valuations violate the stated Bezout bound")
    return [BoundaryPlace(name, (degree-2)*n-1-d, r)
            for name, n, d, r in records]


def analyze_boundary(places: Sequence[BoundaryPlace], *, genus: int,
                     complete: bool = False) -> dict:
    """Check the exact time-degree/missing-sheet tests at their stated scope."""
    if complete is not True:
        raise ValueError("Incomplete boundary input gives no mate-exclusion conclusion")
    if not _integer(genus) or genus < 0 or not places:
        raise ValueError("Require a nonnegative genus and nonempty boundary")
    if len({p.name for p in places}) != len(places):
        raise ValueError("Boundary names must be distinct")
    for p in places:
        if not _integer(p.eta_order) or not _integer(p.residue_degree) or p.residue_degree <= 0:
            raise ValueError("Orders and residue degrees must be exact integers")
        if p.finite_value_group is not None and (p.residue_degree != 1 or p.eta_order < 0):
            raise ValueError("Value grouping requires individual geometric finite ends")
    divisor_degree = sum(p.eta_order*p.residue_degree for p in places)
    if divisor_degree != 2*genus-2:
        raise ValueError("The full differential divisor does not have degree 2g-2")
    nu = sum(max(-p.eta_order-1, 0)*p.residue_degree for p in places)
    poles = [p for p in places if p.eta_order <= -2]
    finite = [p for p in places if p.eta_order >= 0]
    simple = [p.name for p in places if p.eta_order == -1]
    rational_violations = [p.name for p in finite if p.eta_order+1 > nu]
    plane_violations = [p.name for p in finite if p.eta_order+1 >= nu]
    groups: dict[str, int] = defaultdict(int)
    for p in finite:
        if p.finite_value_group is not None:
            groups[p.finite_value_group] += p.eta_order+1
    group_violations = [name for name, total in groups.items() if total >= nu]
    bp = sum(p.residue_degree for p in poles)
    bf = sum(p.residue_degree for p in finite)
    result = {
        "scope": "CONDITIONAL_ON_CERTIFIED_COMPLETE_SOURCE_BOUNDARY",
        "nu": nu, "genus": genus, "pole_ends": bp, "finite_ends": bf,
        "simple_poles": simple, "rational_local_degree_violations": rational_violations,
        "strict_plane_budget_violations": plane_violations,
        "grouped_plane_budget_violations": group_violations,
        "RH_finite_ramification": sum(p.eta_order*p.residue_degree for p in finite),
        "RH_required": nu+2*genus+bp-2,
        "plane_ramification_capacity": bf*(nu-2),
    }
    if simple or nu == 0 or rational_violations:
        result["status"] = "CONDITIONAL_NO_RATIONAL_TIME"
    elif plane_violations or group_violations or nu == 2:
        result["status"] = "CONDITIONAL_NO_POLYNOMIAL_MATE"
    elif not finite:
        result["status"] = "DEGREE_ONE_IF_A_MATE_EXISTS"
    else:
        result["status"] = "NO_BUDGET_OBSTRUCTION_NOT_A_MATE_CERTIFICATE"
    return result
