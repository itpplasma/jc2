#!/usr/bin/env python3
"""Exact controls for the source collision consumer; no source geometry is certified."""
from __future__ import annotations
from fractions import Fraction
from itertools import permutations
from math import gcd, prod
from pathlib import Path
import hashlib
import json
import sys
from balance_core import compose, power, transitive

Pattern = tuple[tuple[int, ...], tuple[int, ...], int, int]


def check_pair(p: int, q: int) -> None:
    if type(p) is not int or type(q) is not int or not 2 <= p < q or gcd(p, q) != 1:
        raise ValueError("expected coprime integers 2 <= p < q")


def patterns(p: int, q: int) -> list[Pattern]:
    """Enumerate the six PROVED order/count rows, not arbitrary curves or covers."""
    check_pair(p, q)
    L = p + q
    inherited = [a for a in range(2, q + 1) if p % a == 0 or q % a == 0]
    out: set[Pattern] = set()

    def add(ex: tuple[int, ...], new: tuple[int, ...], v: int, sign: int) -> None:
        if v < 0 or len(new) + v == 0 or len(ex) + len(new) > 2:
            return
        orders = ex + new
        if len(orders) == 2 and gcd(*orders) != 1:
            return
        if any(gcd(a, L) != 1 for a in new):
            return
        out.add((tuple(sorted(ex)), tuple(sorted(new)), v, sign))

    if L % 2 == 0:
        add((), (), (L + 2) // 2, -1)
    for A in inherited:
        if (L + A + 1) % (2 * A) == 0:
            add((A,), (), (L + A + 1) // (2 * A), -1)
        for B in inherited:
            if (L + A + B) % (2 * A * B) == 0:
                add((A, B), (), (L + A + B) // (2 * A * B), -1)
    add((), (L + 1,), 0, 1)
    for A in inherited:
        add((A,), (L + A,), 0, 1)
    for v in range(1, (L + 2) // 2 + 1):
        denominator = 2 * v - 1
        if (L - 1) % denominator == 0 and (L - 1) // denominator >= 2:
            add((), ((L - 1) // denominator,), v, -1)
        for A in inherited:
            denominator = 2 * v * A - 1
            if (L - A) % denominator == 0 and (L - A) // denominator >= 2:
                add((A,), ((L - A) // denominator,), v, -1)
    for A in range(2, L - 1):
        for B in range(A, L - A + 1):
            if (L - A - B) % (2 * A * B) == 0:
                add((), (A, B), (L - A - B) // (2 * A * B), -1)
    return sorted(out)


def initial_values(p: int, q: int, pattern: Pattern) -> tuple[Fraction, int]:
    ex, new, v, sign = pattern
    L = p + q
    cap_orders = new + (1,) * v
    initial_e = [(-pow(a, -1, L)) % L for a in cap_orders]
    initial_alpha = [(e * a + 1) // L for e, a in zip(initial_e, cap_orders)]
    Q = prod(ex + new)
    mu0 = p * q * (sum((Fraction(alpha, a) for alpha, a in
                        zip(initial_alpha, cap_orders)), Fraction(0)) + Fraction(sign, Q))
    return mu0, sum(initial_e)


def survives_numeric_filters(p: int, q: int, pattern: Pattern, K: int) -> bool:
    if type(K) is not int or K < 0:
        raise ValueError("K must be a nonnegative integer")
    mu0, M0 = initial_values(p, q, pattern)
    mu, M = mu0 + p * q * K, M0 + (p + q) * K
    if mu.denominator != 1 or mu <= 1 or mu - M < 1 or 2 * M > mu:
        return False
    for z in (p, q):
        full_cycles = mu / z - sum((Fraction(1, A) for A in pattern[0]
                                   if z % A == 0), Fraction(0))
        if full_cycles.denominator != 1 or full_cycles < 0:
            return False
    return True


def exhaustive_small_pair(p: int, q: int) -> dict:
    check_pair(p, q)
    coefficient = 2 * (p + q) - p * q
    if coefficient <= 0:
        raise ValueError("collision inequality does not provide a finite upper bound here")
    rows, all_patterns = [], patterns(p, q)
    for pat in all_patterns:
        mu0, M0 = initial_values(p, q, pat)
        Kmax = int((mu0 - 2 * M0) // coefficient)
        for K in range(max(0, Kmax + 1)):
            if survives_numeric_filters(p, q, pat, K):
                rows.append({"pattern": pat, "K": K, "mu": int(mu0 + p * q * K),
                             "missing_degree": M0 + (p + q) * K})
    return {"p": p, "q": q, "all_template_count": len(all_patterns),
            "remaining_numeric_records": rows,
            "remaining_degrees": sorted({row["mu"] for row in rows}),
            "source_realization": "NOT_ASSERTED"}


def run() -> dict:
    counts = {}
    for k in range(10001):
        mu, M, d = 10 + 12 * k, 6 + 7 * k, 4 + 5 * k
        assert mu == M + d and 2 * M - mu == 2 + 2 * k > 0
        assert ((mu + 1) // 2 - 1) - (d - 1) == 1 + k
    counts["infinite_exterior_family_formula_instances"] = 10001

    tested = 0
    for mu in range(2, 102):
        for M in range(mu + 1):
            for b in range(2, 9):
                residual = mu - b * M
                if residual >= 0:
                    assert M <= mu // b and 2 * M <= mu
                if 2 * M > mu:
                    assert residual < 0
                tested += 1
    counts["pointwise_capacity_instances"] = tested

    reports = [exhaustive_small_pair(3, 4), exhaustive_small_pair(3, 5)]
    assert reports[0]["remaining_degrees"] == [4, 6, 12]
    assert reports[1]["remaining_degrees"] == [6, 10, 15, 30]
    quadratic = [exhaustive_small_pair(2, q) for q in range(3, 52, 2)]
    assert all(not r["remaining_degrees"] for r in quadratic)
    counts["exact_template_families_with_proved_K_cutoff"] = len(reports) + len(quadratic)

    action_count = 0
    for degree in range(2, 7):
        identity = tuple(range(degree))
        perms = list(permutations(range(degree)))
        involutions = [x for x in perms if power(x, 2) == identity]
        for q in (3, 5, 7, 9):
            odd_elements = [y for y in perms if power(y, q) == identity]
            for x in involutions:
                for y in odd_elements:
                    if not transitive(x, y):
                        continue
                    m = compose(x, y)
                    fixed = sum(i == j for i, j in enumerate(m))
                    assert 2 * fixed < degree
                    action_count += 1
    counts["transitive_involution_odd_order_actions"] = action_count

    negative_template: Pattern = ((), (), 6, -1)
    assert initial_values(3, 7, negative_template) == (105, 54)
    assert not survives_numeric_filters(3, 7, negative_template, 2)
    assert all(survives_numeric_filters(3, 7, negative_template, K) for K in range(3, 103))
    counts["negative_coefficient_numeric_survivors_not_covers"] = 100

    rejected = 0
    for call in (lambda: exhaustive_small_pair(3, 7),
                 lambda: patterns(3, 6), lambda: patterns(True, 3),
                 lambda: patterns(4, 3),
                 lambda: survives_numeric_filters(3, 7, negative_template, -1)):
        try:
            call()
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("invalid scope was accepted")
    counts["scope_mutations_rejected"] = rejected
    return {"status": "PASS_SCOPED_EXACT_CHECKS", "python": sys.version.split()[0],
            "counts": counts, "small_pair_reports": reports,
            "quadratic_pair_reports": quadratic,
            "source_geometry_verified": False, "independent_review": "NOT_RUN",
            "JC2_proved": False,
            "sha256": {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                       for name in ("balance_core.py", "check_source_collision.py")}}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True, default=str))
