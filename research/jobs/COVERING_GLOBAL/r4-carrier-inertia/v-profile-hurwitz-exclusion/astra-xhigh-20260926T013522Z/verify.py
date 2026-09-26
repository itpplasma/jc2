#!/usr/bin/env python3
"""Exact Hurwitz witness oracle; standard library, no search or CAS needed."""
import copy
import itertools
import json
from collections import Counter
from pathlib import Path

N = 11
LETTERS = set(range(1, N + 1))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def act(cycles, letter):
    for cycle in cycles:
        if letter in cycle:
            return cycle[(cycle.index(letter) + 1) % len(cycle)]
    return letter


def validate_factor(cycles):
    used = [a for c in cycles for a in c]
    require(all(len(c) >= 2 for c in cycles), "short cycle")
    require(len(used) == len(set(used)) and set(used) <= LETTERS,
            "cycles are not disjoint permutations of eleven letters")


def cycle_type(cycles):
    return tuple(sorted([len(c) for c in cycles]
                        + [1] * (N - sum(map(len, cycles))), reverse=True))


def check_tuple(factors, partition):
    require(len(factors) == 10, "wrong number of branch factors")
    for factor in factors:
        validate_factor(factor)
    require(all(cycle_type(f) == (3, 3, 1, 1, 1, 1, 1)
                for f in factors[:3]), "wrong D inertia")
    require(all(cycle_type(f) == (2,) + (1,) * 9
                for f in factors[3:9]), "wrong D-prime inertia")
    require(cycle_type(factors[-1]) == tuple(partition), "wrong pole type")
    for start in LETTERS:
        end = start
        for factor in reversed(factors):
            end = act(factor, end)
        require(end == start, "product is not identity")
    reached = {1}
    while True:
        more = reached | {act(f, a) for a in reached for f in factors}
        if more == reached:
            break
        reached = more
    require(reached == LETTERS, "not transitive on all eleven letters")
    deficit = sum(N - len(cycle_type(f)) for f in factors)
    g = (9 - len(partition)) // 2
    require(g in range(5) and 2 * g + len(partition) == 9, "wrong profile")
    require(deficit == 2 * N - 2 + 2 * g, "wrong Riemann-Hurwitz sum")
    # Transitive prime degree plus any of the six transpositions forces S_11,
    # by the conjugate-edge graph argument proved in result.md / input review.
    return g


def decode(row):
    a, c = row['A'], row['C']
    require(len(a) == len(c) == 6 and len(row['T']) == 6, "bad record")
    A = [a[:3], a[3:]]
    B = [cycle[::-1] for cycle in A]
    C = [c[:3], c[3:]]
    require(all(len(t) == 2 for t in row['T']), "bad transposition")
    rho, offset = [], 1
    for length in row['lambda']:
        require(length >= 1, "nonpositive pole")
        if length > 1:
            rho.append(list(range(offset, offset + length))[::-1])
        offset += length
    require(offset == N + 1, "pole degrees do not sum to eleven")
    return [A, B, C] + [[t] for t in row['T']] + [rho]


def expected_partitions():
    # Independent exhaustive specification: multiset enumeration, not the
    # recursive partition enumeration used by the scratch witness search.
    return {tuple(reversed(p)) for k in (1, 3, 5, 7, 9)
            for p in itertools.combinations_with_replacement(range(1, 12), k)
            if sum(p) == N}


def must_reject(factors, partition, expected_error):
    try:
        check_tuple(factors, partition)
    except ValueError as error:
        require(str(error) == expected_error, "control failed for wrong reason")
        return
    raise ValueError("mutated control accepted")


def main():
    packet = json.loads(Path(__file__).with_name('witnesses.json').read_text())
    require(packet['degree'] == N, "wrong degree")
    rows = packet['witnesses']
    seen = [tuple(r['lambda']) for r in rows]
    require(len(set(seen)) == len(seen), "duplicate partition")
    require(set(seen) == expected_partitions(), "incomplete pole inventory")
    counts = Counter(check_tuple(decode(row), row['lambda']) for row in rows)

    # Positive control: the transparent genus-zero family member in result.md.
    A = [[1, 2, 3], [4, 5, 6]]
    C = [[6, 7, 8], [9, 10, 11]]
    T = [[6, 7], [6, 8], [9, 10], [9, 11], [1, 6], [6, 9]]
    positive = [A, [c[::-1] for c in A], C] + [[t] for t in T] + [[[1, 9, 6]]]
    check_tuple(positive, [3] + [1] * 8)

    # Check the whole displayed uniform family against the stated products,
    # not just the independently generated 28-row catalogue.
    joins = [[6, 2], [6, 3], [9, 4], [9, 5]]
    products = [[[1, 6, 9]], [[1, 6, 9], [2, 7, 8]],
                [[1, 3, 2, 7, 8, 6, 9]],
                [[1, 3, 2, 7, 8, 6, 9], [4, 10, 11]],
                [[1, 3, 2, 7, 8, 6, 5, 4, 10, 11, 9]]]
    for g, product in enumerate(products):
        transpositions = joins[:g] + T[g:]
        family = [A, [c[::-1] for c in A], C]
        family += [[t] for t in transpositions] + [[c[::-1] for c in product]]
        require(check_tuple(family, cycle_type(product)) == g, "wrong family genus")

    # Correct local types, product and genus, but disconnected on eleven letters.
    disconnected = [A, [c[::-1] for c in A], A]
    disconnected += [[[1, 2]], [[1, 3]], [[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]]]
    disconnected += [[[4, 6, 5]]]
    must_reject(disconnected, [3] + [1] * 8, "not transitive on all eleven letters")
    mutated = copy.deepcopy(positive)
    mutated[3] = [[6, 8]]
    must_reject(mutated, [3] + [1] * 8, "product is not identity")
    mutated = copy.deepcopy(positive)
    mutated[0] = [[1, 2, 3]]
    must_reject(mutated, [3] + [1] * 8, "wrong D inertia")
    must_reject(positive, [2, 2] + [1] * 7, "wrong pole type")
    print(f"PASS: {len(rows)} exact S_11 tuples; profile counts {dict(sorted(counts.items()))}")
    print("PASS: uniform five-genus construction against its displayed products")
    print("PASS: complete pole partitions; positive, disconnected, product, inertia and pole controls")


if __name__ == '__main__':
    main()
