#!/usr/bin/env python3
"""Exact finite replay of the same-tube nodal boundary presentation.

The oracle is the symbolic cocycle proof in the companion author packet.
This checker instead constructs the integer cellular matrix of the cover.
It uses no CAS, group-order oracle, floating point, or expected matrix.
"""

from argparse import ArgumentParser
from functools import reduce
from math import gcd


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def permutation(n, *cycles):
    p = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            p[i - 1] = j - 1
    return tuple(p)


def iw(word):
    return [-letter for letter in word[::-1]]


def power(word, exponent):
    return word * exponent if exponent >= 0 else iw(word) * (-exponent)


def commutator(w, z):
    return w + z + iw(w) + iw(z)


def evaluate(word, images, exponents):
    p = tuple(range(len(images[0])))
    exponent = 0
    for letter in word:
        index = abs(letter) - 1
        q = images[index]
        if letter < 0:
            q = inverse(q)
        p = compose(p, q)
        exponent += (1 if letter > 0 else -1) * exponents[index]
    return p, exponent


def presentation(d, edges, framing=None):
    """Return exact words and the G_n=S_n x_Z/2 Z lifts."""
    n, node_count = d + 2, len(edges)
    if framing is None:
        framing = 2 * node_count
    images = [
        permutation(n, (1, 2)),
        permutation(n, tuple(range(2, n))),
        permutation(n, tuple(range(1, n))),
        permutation(n, tuple(range(2, n + 1))),
        permutation(n, tuple(range(1, n + 1))),
    ]
    images += [permutation(n, (1, x), (2, y)) for x, y in edges]
    exponents = [1, d + 1, d, d + 2, d + 1] + [0] * node_count
    m, u, v, x, y = [[i] for i in range(1, 6)]
    relators = [
        power(u, d) + power(v, -d - 1),
        m + v + iw(u),
        power(x, d + 1) + power(y, -d - 2),
        m + y + iw(x),
    ]
    node_word = []
    for j in range(node_count):
        s = [6 + j]
        a = s + m + iw(s)
        b = iw(s) + m + s
        relators.append(commutator(m, a))
        node_word += a + b
    cusp_longitude = power(u, d) + power(m, -d * (d + 1))
    outer_longitude = power(x, d + 1) + power(m, -(d + 1) * (d + 2))
    relators.append(
        iw(outer_longitude) + cusp_longitude + node_word + power(m, -framing)
    )
    return images, exponents, relators


def integer_rank(rows):
    """Rank over Q by exact sparse row elimination and primitive rescaling."""
    pivots = {}
    for source in rows:
        row = {i: x for i, x in enumerate(source) if x}
        while row:
            column = min(row)
            if column not in pivots:
                divisor = reduce(gcd, (abs(x) for x in row.values()))
                sign = 1 if row[column] > 0 else -1
                row = {i: sign * x // divisor for i, x in row.items()}
                pivots[column] = row
                break
            pivot = pivots[column]
            a, b = pivot[column], row[column]
            keys = row.keys() | pivot.keys()
            row = {
                i: value
                for i in keys
                if (value := a * row.get(i, 0) - b * pivot.get(i, 0))
            }
            if row:
                divisor = reduce(gcd, (abs(x) for x in row.values()))
                row = {i: x // divisor for i, x in row.items()}
    return len(pivots)


def cover_betti(images, relators):
    """Cellular degree-one cover rank; right action is inverse permutation."""
    n, generator_count = len(images[0]), len(images)
    inverse_images = [inverse(p) for p in images]
    seen, queue = {0}, [0]
    for vertex in queue:
        for p in images + inverse_images:
            target = p[vertex]
            if target not in seen:
                seen.add(target)
                queue.append(target)
    assert len(seen) == n, "The cover must be connected."
    rows = []
    for word in relators:
        for start in range(n):
            row = [0] * (n * generator_count)
            vertex = start
            for letter in word:
                j = abs(letter) - 1
                if letter > 0:
                    row[vertex * generator_count + j] += 1
                    vertex = inverse_images[j][vertex]
                else:
                    vertex = images[j][vertex]
                    row[vertex * generator_count + j] -= 1
            assert vertex == start, "A relator does not close in this cover."
            rows.append(row)
    rank = integer_rank(rows)
    return n * generator_count - (n - 1) - rank, rank


def check_record(d, edges, label):
    n, node_count = d + 2, len(edges)
    images, exponents, relators = presentation(d, edges)
    identity = tuple(range(n))
    assert all(evaluate(w, images, exponents) == (identity, 0) for w in relators)
    betti, rank = cover_betti(images, relators)
    resonant = node_count == d
    assert betti == n * node_count + 1 + int(resonant)
    assert rank == 4 * n - int(resonant)
    # Independent Euler count from the retained smooth stratum and points.
    source_curve_chi = d * (-2 * node_count) + 1 + node_count * (d - 2)
    pb_target = 2 - source_curve_chi
    assert betti - pb_target == int(resonant)
    print(f"d={d} N={node_count} {label}: rank={rank}, b1={betti}, PB={pb_target}")
    return images, exponents, relators, betti


def mutations(d, edges, correct_betti):
    n, node_count = d + 2, len(edges)
    identity = tuple(range(n))
    images, exponents, relators = presentation(d, edges, framing=2 * node_count + 2)
    # The erroneous framing still defines a permutation cover but not the
    # advertised integral lift: its last relator has central exponent -2.
    assert evaluate(relators[-1], images, exponents) == (identity, -2)
    mutated_betti, _ = cover_betti(images, relators)
    assert mutated_betti != correct_betti
    images, exponents, relators = presentation(d, edges)
    unglued_betti, _ = cover_betti(images, relators[:-1])
    assert unglued_betti == correct_betti + d - 1
    # Break the cusp meridian image while retaining its abelian exponent.
    broken_images = images.copy()
    broken_images[1] = identity
    assert any(evaluate(w, broken_images, exponents)[0] != identity for w in relators)
    print(f"d={d}: three framing/omitted-gluing/meridian mutation controls rejected")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-d", type=int, default=6)
    args = parser.parse_args()
    assert args.max_d >= 2
    for d in range(2, args.max_d + 1):
        n = d + 2
        chain = [(j, j + 1) for j in range(3, n)]
        edges = chain + [(3, 4)]
        _, _, _, betti = check_record(d, edges, "resonant-chain")
        star = [(3, j) for j in range(4, n + 1)] + [(3, n)]
        check_record(d, star, "resonant-star")
        check_record(d, chain, "nonresonant-lower")
        check_record(d, edges + [(3, 4)], "nonresonant-upper")
        mutations(d, edges, betti)
    print("PASS: exact cellular ranks, peripheral lifts, Euler comparison, and mutations")


if __name__ == "__main__":
    main()
