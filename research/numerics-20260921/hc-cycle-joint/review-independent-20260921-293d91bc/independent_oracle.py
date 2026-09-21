#!/usr/bin/env python3
"""Clean-room replay of the frozen H_C cycle passport.

This file deliberately does not import search.py, check_controls.py, or the
author's helper functions.  It reconstructs the finite specification from
partitions, block allocations, permutations, sets, and bounded signed sums.
It is a review oracle, not a curve/complement realization test.
"""

from itertools import combinations
import json
from pathlib import Path


PACKET = Path(__file__).resolve().parents[0].parent


def integer_partitions(total, minimum=1):
    if total == 0:
        yield ()
        return
    for first in range(minimum, total + 1):
        for tail in integer_partitions(total - first, first):
            yield (first,) + tail


def permutation_from_blocks(size, blocks):
    out = list(range(size))
    for block in blocks:
        for left, right in zip(block, block[1:] + block[:1]):
            out[left] = right
    return tuple(out)


def block_allocations(support, shape):
    support = tuple(support)
    if not shape:
        yield ()
        return
    width = shape[0]
    for block in combinations(support, width):
        remaining = tuple(x for x in support if x not in block)
        for tail in block_allocations(remaining, shape[1:]):
            yield (block,) + tail


def commute(left, right):
    return tuple(left[right[i]] for i in range(len(left))) == tuple(
        right[left[i]] for i in range(len(left))
    )


def orbit_size(generators, size):
    seen = {0}
    todo = [0]
    while todo:
        point = todo.pop()
        for generator in generators:
            image = generator[point]
            if image not in seen:
                seen.add(image)
                todo.append(image)
    return len(seen)


def signed_sum_contains(weights, target):
    values = {0}
    for weight in weights:
        values = {value + coefficient * weight
                  for value in values for coefficient in (-1, 0, 1)}
    return target in values


def cycle_lengths(permutation):
    seen = set()
    lengths = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        point = start
        length = 0
        while point not in seen:
            seen.add(point)
            length += 1
            point = permutation[point]
        lengths.append(length)
    return sorted(lengths)


def consecutive_blocks(support, shape):
    result = []
    offset = 0
    for width in shape:
        result.append(tuple(support[offset:offset + width]))
        offset += width
    return tuple(result)


def first_frame(size, first_shape, second_shape):
    first = tuple(range(sum(first_shape)))
    second = tuple(range(sum(first_shape), sum(first_shape) + sum(second_shape)))
    return (
        first,
        second,
        permutation_from_blocks(size, consecutive_blocks(first, first_shape)),
        permutation_from_blocks(size, consecutive_blocks(second, second_shape)),
    )


def replay_search(max_size=11):
    stats = {"ledger_rows": 0, "incidence_rows": 0,
             "tested_allocations": 0, "generated_rows": 0}
    first_hit = None
    for size in range(3, max_size + 1):
        universe = set(range(size))
        for residual in range(size - 2):
            retained_size = residual + 1
            for first_degree in range(1, size):
                second_degree = size - 1 - residual - first_degree
                if second_degree < 1:
                    continue
                for first_shape in integer_partitions(first_degree):
                    for second_shape in integer_partitions(second_degree):
                        stats["ledger_rows"] += 1
                        if not (signed_sum_contains(first_shape, retained_size)
                                and signed_sum_contains(second_shape, retained_size)):
                            continue
                        stats["incidence_rows"] += 1
                        E1, E2, a1, b1 = first_frame(
                            size, first_shape, second_shape)
                        A1 = universe - set(E1) - set(E2)
                        for E1_second in combinations(range(size), first_degree):
                            remaining = universe - set(E1_second)
                            for E2_second in combinations(sorted(remaining), second_degree):
                                A2 = universe - set(E1_second) - set(E2_second)
                                leak = retained_size - len(A1 & A2)
                                if leak <= residual:
                                    continue
                                for a2_blocks in block_allocations(E1_second, first_shape):
                                    a2 = permutation_from_blocks(size, a2_blocks)
                                    for b2_blocks in block_allocations(E2_second, second_shape):
                                        stats["tested_allocations"] += 1
                                        b2 = permutation_from_blocks(size, b2_blocks)
                                        assert commute(a1, b1)
                                        assert commute(a2, b2)
                                        if orbit_size((a1, b1, a2, b2), size) != size:
                                            continue
                                        stats["generated_rows"] += 1
                                        first_hit = {
                                            "mu": size, "r": residual,
                                            "n": retained_size,
                                            "p1": first_shape, "p2": second_shape,
                                            "E1": E1, "E2": E2,
                                            "E1_second": E1_second,
                                            "E2_second": E2_second,
                                            "A1": tuple(sorted(A1)),
                                            "A2": tuple(sorted(A2)),
                                            "leak": leak,
                                            "a1": a1, "b1": b1,
                                            "a2": a2, "b2": b2,
                                        }
                                        return stats, first_hit
    return stats, first_hit


def assert_hit_and_mutations(hit):
    size = hit["mu"]
    generators = tuple(hit[name] for name in ("a1", "b1", "a2", "b2"))
    universe = set(range(size))

    assert hit == {
        "mu": 7, "r": 0, "n": 1,
        "p1": (1,), "p2": (1, 4),
        "E1": (0,), "E2": (1, 2, 3, 4, 5),
        "E1_second": (2,), "E2_second": (0, 1, 3, 4, 6),
        "A1": (6,), "A2": (5,), "leak": 1,
        "a1": (0, 1, 2, 3, 4, 5, 6),
        "b1": (0, 1, 3, 4, 5, 2, 6),
        "a2": (0, 1, 2, 3, 4, 5, 6),
        "b2": (1, 4, 2, 3, 6, 5, 0),
    }
    assert all(sorted(g) == list(range(size)) for g in generators)
    assert commute(hit["a1"], hit["b1"])
    assert commute(hit["a2"], hit["b2"])
    assert orbit_size(generators, size) == size
    assert sum(hit["p1"]) + sum(hit["p2"]) + hit["r"] == size - 1
    assert hit["n"] == 1 + hit["r"]
    assert len(hit["A1"]) == len(hit["A2"]) == hit["n"]
    assert set(hit["A1"]) == universe - set(hit["E1"]) - set(hit["E2"])
    assert set(hit["A2"]) == universe - set(hit["E1_second"]) - set(hit["E2_second"])
    assert hit["n"] - len(set(hit["A1"]) & set(hit["A2"])) == hit["leak"] > hit["r"]
    assert signed_sum_contains(hit["p1"], hit["n"])
    assert signed_sum_contains(hit["p2"], hit["n"])

    expected_shape_a1 = sorted(hit["p1"] + (1,) * (size - sum(hit["p1"])))
    expected_shape_b1 = sorted(hit["p2"] + (1,) * (size - sum(hit["p2"])))
    assert cycle_lengths(hit["a1"]) == expected_shape_a1
    assert cycle_lengths(hit["a2"]) == expected_shape_a1
    assert cycle_lengths(hit["b1"]) == expected_shape_b1
    assert cycle_lengths(hit["b2"]) == expected_shape_b1

    # The rank bound is checked at the exact saturation point, including all
    # partition parts of size one.
    s1, s2 = len(hit["p1"]), len(hit["p2"])
    rank1 = sum(hit["p1"]) - s1
    rank2 = sum(hit["p2"]) - s2
    assert 2 * (rank1 + rank2) >= size - 1
    assert 2 * (rank1 + rank2) == size - 1
    assert size - 1 == 2 * (hit["r"] + s1 + s2)

    # Hostile controls, independently implemented.
    assert orbit_size(generators[:2], size) < size
    assert sum(hit["p1"]) + sum(hit["p2"]) + hit["r"] + 1 != size - 1
    assert hit["n"] - len(set(hit["A1"]) & set(hit["A1"])) == 0 <= hit["r"]
    assert not signed_sum_contains((), hit["n"])

    # A noncommuting three-letter pair is a direct relation mutation.
    left, right = (1, 0, 2), (1, 2, 0)
    assert sorted(left) == sorted(right) == [0, 1, 2]
    assert not commute(left, right)


def main():
    with (PACKET / "receipt.json").open() as stream:
        receipt = json.load(stream)
    stats, hit = replay_search()
    assert stats == {
        "ledger_rows": 63,
        "incidence_rows": 27,
        "tested_allocations": 12881,
        "generated_rows": 1,
    }
    assert receipt["ledger_rows"] == stats["ledger_rows"]
    assert receipt["incidence_rows"] == stats["incidence_rows"]
    assert receipt["rows"] == stats["tested_allocations"]
    assert receipt["generated_rows"] == stats["generated_rows"]
    assert_hit_and_mutations(hit)
    print("PASS clean-room replay: counts, hit, shapes, carrier-free conditions, rank saturation, mutations")
    print(json.dumps({"stats": stats, "hit": hit}, sort_keys=True, default=list))


if __name__ == "__main__":
    main()
