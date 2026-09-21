#!/usr/bin/env python3
"""Exact marked Seifert/cap arithmetic. This does not certify source geometry."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, prod
from typing import Literal, Sequence

Pair = tuple[int, int]
Matrix2 = tuple[Pair, Pair]


def integer(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("An exact integer is required")
    return n


def primitive(pair: Pair) -> Pair:
    if len(pair) != 2:
        raise ValueError("A slope has two coordinates")
    a, t = map(integer, pair)
    if gcd(a, t) != 1:
        raise ValueError("A slope must be primitive and nonzero")
    return a, t


def cone(pair: Pair) -> Pair:
    a, t = primitive(pair)
    if a < 2:
        raise ValueError("An existing exceptional fibre has order at least two")
    return a, t


@dataclass(frozen=True)
class Verdict:
    result: Literal["S3_GIVEN_MARKED_INPUTS", "NOT_S3", "UNKNOWN"]
    reason: str
    determinant: int | None = None
    source_certified: bool = False


def determinant(matrix: Sequence[Sequence[int | Fraction]]) -> Fraction:
    """Independent rational elimination, with no Seifert determinant formula."""
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("The matrix must be square")
    answer = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            answer = -answer
        p = a[j][j]
        answer *= p
        for i in range(j + 1, n):
            scale = a[i][j] / p
            for k in range(j + 1, n):
                a[i][k] -= scale * a[j][k]
            a[i][j] = 0
    return answer


def filling_matrix(cones: Sequence[Pair], slopes: Sequence[Pair]) -> list[list[int]]:
    pairs = [cone(x) for x in cones] + [primitive(x) for x in slopes]
    n = len(pairs)
    a = [[0] * (n + 1) for _ in range(n + 1)]
    for i, (order, twist) in enumerate(pairs):
        a[i][i], a[i][-1] = order, twist
        a[-1][i] = 1
    return a


def seifert_test(g: int, cones: Sequence[Pair], slopes: Sequence[Pair], *,
                 actual_caps_certified: bool) -> Verdict:
    """Classify only a supplied whole-Seifert gluing with actual solid caps.

    The caller's certificate is a mathematical premise, not verified by code.
    Missing cap topology/marking must remain UNKNOWN.
    """
    if not isinstance(actual_caps_certified, bool):
        raise TypeError("The cap-certificate flag must be a boolean")
    if integer(g) < 0:
        raise ValueError("Genus is nonnegative")
    cp = [cone(x) for x in cones]
    sp = [primitive(x) for x in slopes]
    if not sp:
        raise ValueError("At least one original boundary component is required")
    if not actual_caps_certified:
        return Verdict("UNKNOWN", "Actual cap topology or collar marking not certified")
    fibres = sum(a == 0 for a, _ in sp)
    if fibres:
        free_rank = 2 * g + fibres - 1
        finite_factors = len(cp) + sum(abs(a) > 1 for a, _ in sp)
        if free_rank or finite_factors:
            return Verdict("NOT_S3", "Nontrivial fibre-filling free-product quotient")
        return Verdict("S3_GIVEN_MARKED_INPUTS", "One fibre filling of a cone-free disc remainder")
    normalized = [(abs(a), t if a > 0 else -t) for a, t in sp]
    total_cones = len(cp) + sum(a > 1 for a, _ in normalized)
    if g:
        return Verdict("NOT_S3", "Nontrivial closed-surface quotient")
    if total_cones >= 3:
        return Verdict("NOT_S3", "Nontrivial triangle-group quotient")
    rational_e = sum((Fraction(b, a) for a, b in cp + normalized), Fraction(0))
    value = prod(a for a, _ in cp + normalized) * rational_e
    if value.denominator != 1:
        raise ArithmeticError("The integral presentation determinant was not integral")
    value = int(value)
    if abs(value) == 1:
        return Verdict("S3_GIVEN_MARKED_INPUTS", "Lens-space determinant has absolute value one", value)
    return Verdict("NOT_S3", "Nontrivial lens-space homology", value)


def two_cone_with_cap_types(cones: Sequence[Pair], caps: Sequence[tuple[str, Pair | None]]) -> Verdict:
    if len(cones) != 2:
        raise ValueError("Actual-complement rigidity here needs exactly two cones")
    for x in cones:
        cone(x)
    if not caps:
        raise ValueError("At least one boundary torus is required")
    if any(kind not in ("solid", "nonsolid", "unknown") for kind, _ in caps):
        raise ValueError("Unknown cap-certificate kind")
    if any(kind == "nonsolid" for kind, _ in caps):
        return Verdict("NOT_S3", "Actual-complement rigidity forbids a nonsolid cap")
    if any(kind == "unknown" or slope is None for kind, slope in caps):
        return Verdict("UNKNOWN", "Actual cap topology or slope not supplied")
    return seifert_test(0, cones, [s for _, s in caps if s is not None], actual_caps_certified=True)


def continuant(bs: Sequence[int]) -> int:
    a, b = 1, 0
    for x in reversed(bs):
        if integer(x) < 2:
            raise ValueError("Tail weights are -b with b>=2")
        a, b = x * a - b, a
    return a


def cap_meridian(b0: int, tail: Sequence[int]) -> Pair:
    b0 = integer(b0)
    alpha = continuant(tail)
    beta = continuant(tail[1:]) if tail else 0
    return primitive((alpha, -(b0 * alpha - beta)))


def transport(u: Matrix2, slope: Pair) -> Pair:
    if len(u) != 2 or any(len(row) != 2 for row in u):
        raise ValueError("A 2 by 2 collar matrix is required")
    a, b, c, d = (integer(v) for row in u for v in row)
    if abs(a * d - b * c) != 1:
        raise ValueError("A collar basis map must be unimodular")
    x, y = primitive(slope)
    return primitive((a * x + b * y, c * x + d * y))


def canonical_corner(p: int, q: int, e: int, b0: int, tail: Sequence[int]) -> dict[str, int] | None:
    """Check the numerical contract, NOT existence of its marked source chart."""
    p, q, e, b0 = map(integer, (p, q, e, b0))
    if min(p, q, e) < 1 or p + q <= 2:
        raise ValueError("Positive corner orders with p+q>2 are required")
    alpha = continuant(tail)
    beta = continuant(tail[1:]) if tail else 0
    c = b0 * alpha - beta
    a0 = Fraction(c * e - 1, alpha)
    if a0.denominator != 1:
        return None
    k = int(a0) + p + q
    if k < 0 or k % e:
        return None
    winding = k // e
    a = alpha * winding - c
    if a <= 0 or e * a != alpha * (p + q) - 1 or gcd(a, alpha) != 1:
        raise ArithmeticError("The canonical-slope identity failed")
    return {"alpha": alpha, "beta": beta, "a0": int(a0), "k": k,
            "winding": winding, "a": a, "h_coefficient": -alpha}
