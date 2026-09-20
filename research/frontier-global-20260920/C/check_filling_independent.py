#!/usr/bin/env python3
"""Independent support-label and surgery-homology replay.

This intentionally does not import ``check_normalization_filling``.  Labels
are finite support sets, and H_1 is obtained from a small integer Smith
reduction implemented here.  It checks the marking rule and surgery lattice;
it is not a recognizer for the resulting 3-manifold.
"""

from dataclasses import dataclass
from random import Random


@dataclass
class SupportPlumbing:
    weights: list[int]
    support: list[frozenset[int]]
    edges: set[tuple[int, int]]

    @property
    def missing(self) -> list[bool]:
        return [bool(s) for s in self.support]

    def blowup(self, center: tuple[int, ...]) -> None:
        assert len(center) in (1, 2)
        if len(center) == 2:
            self.edges.remove(tuple(sorted(center)))
        new = len(self.weights)
        for vertex in center:
            self.weights[vertex] -= 1
            self.edges.add((vertex, new))
        self.weights.append(-1)
        joined = frozenset().union(*(self.support[vertex] for vertex in center))
        self.support.append(joined)

    def matrix(self, missing_only: bool = False) -> list[list[int]]:
        ids = [i for i, s in enumerate(self.support)
               if not missing_only or s]
        return [[self.weights[i] if i == j else
                 int(tuple(sorted((i, j))) in self.edges)
                 for j in ids] for i in ids]


def smith_diagonal(source: list[list[int]]) -> list[int]:
    """Return absolute Smith diagonal entries using integer row/column ops."""
    if not source or not source[0]:
        return []
    a = [row[:] for row in source]
    rows, cols = len(a), len(a[0])
    pivot = 0
    while pivot < rows and pivot < cols:
        nonzero = next(((i, j) for i in range(pivot, rows)
                        for j in range(pivot, cols) if a[i][j]), None)
        if nonzero is None:
            break
        i, j = nonzero
        a[pivot], a[i] = a[i], a[pivot]
        for row in a:
            row[pivot], row[j] = row[j], row[pivot]

        while True:
            if a[pivot][pivot] < 0:
                a[pivot] = [-x for x in a[pivot]]
            # Euclidean reduction of the pivot row and column.
            while True:
                changed = False
                p = a[pivot][pivot]
                for i in range(pivot + 1, rows):
                    if a[i][pivot]:
                        quotient, _ = divmod(a[i][pivot], p)
                        a[i] = [x - quotient * y
                                for x, y in zip(a[i], a[pivot])]
                        if a[i][pivot]:
                            a[pivot], a[i] = a[i], a[pivot]
                        changed = True
                        break
                if changed:
                    continue
                p = a[pivot][pivot]
                for j in range(pivot + 1, cols):
                    if a[pivot][j]:
                        quotient, _ = divmod(a[pivot][j], p)
                        for i in range(rows):
                            a[i][j] -= quotient * a[i][pivot]
                        if a[pivot][j]:
                            for i in range(rows):
                                a[i][pivot], a[i][j] = a[i][j], a[i][pivot]
                        changed = True
                        break
                if not changed:
                    break

            p = a[pivot][pivot]
            offending = next(((i, j) for i in range(pivot + 1, rows)
                              for j in range(pivot + 1, cols)
                              if a[i][j] % p), None)
            if offending is None:
                break
            # The pivot must divide the whole remaining block.  Adding an
            # offending row to the pivot row exposes a smaller gcd next pass.
            i, _ = offending
            a[pivot] = [x + y for x, y in zip(a[pivot], a[i])]
        pivot += 1
    return [abs(a[i][i]) for i in range(min(rows, cols))]


def surgery_homology(matrix: list[list[int]]) -> tuple[int, tuple[int, ...]]:
    """Return (free H1 rank, non-unit torsion invariant factors)."""
    diagonal = smith_diagonal(matrix)
    return diagonal.count(0), tuple(d for d in diagonal if d > 1)


def identity() -> SupportPlumbing:
    return SupportPlumbing([1, 1], [frozenset({0}), frozenset()], {(0, 1)})


def center_type_controls() -> None:
    seen: set[tuple[bool, ...]] = set()
    for left in (frozenset(), frozenset({0})):
        for right in (frozenset(), frozenset({1})):
            graph = SupportPlumbing([1, 1], [left, right], {(0, 1)})
            graph.blowup((0, 1))
            assert graph.support[2] == left | right
            seen.add(tuple(sorted((bool(left), bool(right)))))
            for vertex in (0, 1):
                graph = SupportPlumbing([1, 1], [left, right], {(0, 1)})
                graph.blowup((vertex,))
                assert graph.support[2] == (left if vertex == 0 else right)
                seen.add((bool(graph.support[vertex]),))
    assert seen == {(False,), (True,), (False, False),
                    (False, True), (True, True)}


def named_controls() -> None:
    positive = identity()
    assert positive.matrix(missing_only=True) == [[1]]
    assert surgery_homology(positive.matrix(missing_only=True)) == (0, ())

    mixed = identity()
    mixed.blowup((0, 1))
    assert mixed.support == [frozenset({0}), frozenset(), frozenset({0})]
    assert mixed.matrix(missing_only=True) == [[0, 1], [1, -1]]
    assert surgery_homology(mixed.matrix(missing_only=True)) == (0, ())

    mutation = identity()
    mutation.blowup((0, 1))
    mutation.support[2] = frozenset()  # deliberate wrong retained label
    assert mutation.matrix(missing_only=True) == [[0]]
    assert surgery_homology(mutation.matrix(missing_only=True)) == (1, ())

    localized = SupportPlumbing(
        [1, 1], [frozenset({0}), frozenset({1})], {(0, 1)})
    assert localized.matrix(missing_only=True) == [[1, 1], [1, 1]]
    assert surgery_homology(localized.matrix(missing_only=True)) == (1, ())
    localized.blowup((0, 1))
    assert localized.support[2] == frozenset({0, 1})
    assert surgery_homology(localized.matrix(missing_only=True)) == (1, ())


def random_replay() -> tuple[int, int]:
    seen: set[tuple[bool, ...]] = set()
    blowups = 0
    for seed in range(64):
        rng = Random(seed)
        graph = identity()
        for _ in range(1 + seed % 16):
            if rng.randrange(2) and graph.edges:
                center = rng.choice(sorted(graph.edges))
            else:
                center = (rng.randrange(len(graph.weights)),)
            seen.add(tuple(sorted(graph.missing[i] for i in center)))
            graph.blowup(center)
            # The full plumbing is related to the initial one by integral
            # blowup congruences; the missing support is the filled boundary.
            assert surgery_homology(graph.matrix()) == (1, ())
            assert surgery_homology(graph.matrix(missing_only=True)) == (0, ())
            blowups += 1
    assert seen == {(False,), (True,), (False, False),
                    (False, True), (True, True)}
    return 64, blowups


if __name__ == "__main__":
    center_type_controls()
    named_controls()
    sequences, blowups = random_replay()
    print("PASS: independent support propagation, identity, mixed-crossing "
          f"mutation, localized control; {sequences} sequences, "
          f"{blowups} exact blowups, all five label types.")
    print("Oracle: support-set unions and in-file integer Smith reduction; "
          "no import of supplied checker.")
    print("Scope: support labels and H1(coker plumbing); no sphere "
          "recognition, resolution, algebraization, or JC2 closure.")
