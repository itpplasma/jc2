#!/usr/bin/env python3
"""Exact marking/blowup controls, not a sphere-recognition or JC2 verifier.

Oracle: divisor classes in the diagonal intersection lattice of blown-up P2.
The plumbing implementation separately updates weights and incidence edges.
"""

from dataclasses import dataclass, field
from random import Random

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


@dataclass
class Plumbing:
    weights: list[int] = field(default_factory=lambda: [1, 1])
    missing: list[bool] = field(default_factory=lambda: [True, False])
    edges: set[tuple[int, int]] = field(default_factory=lambda: {(0, 1)})

    def blowup(self, center: tuple[int, ...]) -> None:
        assert len(center) in (1, 2)
        if len(center) == 2:
            self.edges.remove(tuple(sorted(center)))
        new = len(self.weights)
        self.weights.append(-1)
        self.missing.append(any(self.missing[i] for i in center))
        for i in center:
            self.weights[i] -= 1
            self.edges.add((i, new))

    def matrix(self, missing_only: bool = False) -> sp.Matrix:
        ids = [i for i in range(len(self.weights))
               if not missing_only or self.missing[i]]
        return sp.Matrix([
            [self.weights[i] if i == j else
             int(tuple(sorted((i, j))) in self.edges) for j in ids]
            for i in ids
        ])


@dataclass
class DivisorOracle:
    # Both initial lines represent the hyperplane class. Only infinity is
    # included in the marked effective divisor whose full pullback we track.
    classes: list[list[int]] = field(default_factory=lambda: [[1], [1]])
    multiplicities: list[int] = field(default_factory=lambda: [1, 0])

    def blowup(self, center: tuple[int, ...]) -> None:
        degree = sum(self.multiplicities[i] for i in center)
        for row in self.classes:
            row.append(0)
        for i in center:
            self.classes[i][-1] = -1
        exceptional = [0] * len(self.classes[0])
        exceptional[-1] = 1
        self.classes.append(exceptional)
        self.multiplicities.append(degree)

    def matrix(self) -> sp.Matrix:
        classes = sp.Matrix(self.classes)
        form = sp.diag(1, *([-1] * (classes.cols - 1)))
        return classes * form * classes.T

    def check_total_transform(self) -> None:
        total = sp.Matrix([self.multiplicities]) * sp.Matrix(self.classes)
        assert list(total) == [1] + [0] * (total.cols - 1)


def homology(matrix: sp.Matrix) -> tuple[int, tuple[int, ...]]:
    """H1 of a tree plumbing of genus-zero vertices, via integral surgery."""
    snf = smith_normal_form(matrix, domain=sp.ZZ)
    diagonal = [abs(int(snf[i, i])) for i in range(snf.rows)]
    return diagonal.count(0), tuple(d for d in diagonal if d > 1)


def reverse_missing_blowups(graph: Plumbing) -> sp.Matrix:
    """Only reverse the actual recorded exceptional (-1)-curve blowups."""
    ids = [i for i, flag in enumerate(graph.missing) if flag]
    matrix = graph.matrix(missing_only=True)
    for vertex in reversed(ids):
        if vertex < 2:
            continue
        pos = ids.index(vertex)
        assert matrix[pos, pos] == -1
        keep = [j for j in range(len(ids)) if j != pos]
        column = matrix.extract(keep, [pos])
        # Schur complement records the geometric (-1)-curve blowdown.
        matrix = matrix.extract(keep, keep) + column * column.T
        ids.pop(pos)
    return matrix


def controls() -> None:
    graph = Plumbing()
    assert homology(graph.matrix()) == (1, ())
    assert graph.matrix(missing_only=True) == sp.Matrix([[1]])
    assert homology(graph.matrix(missing_only=True)) == (0, ())

    graph.blowup((0, 1))
    assert graph.missing == [True, False, True]
    assert graph.matrix(missing_only=True) == sp.Matrix([[0, 1], [1, -1]])
    assert reverse_missing_blowups(graph) == sp.Matrix([[1]])

    # Mutation: filling the exceptional curve at a mixed crossing changes
    # the output to the zero-weight sphere bundle, whose H1 has rank one.
    graph.missing[2] = False
    assert graph.matrix(missing_only=True) == sp.Matrix([[0]])
    assert homology(graph.matrix(missing_only=True)) == (1, ())

    localized = Plumbing(missing=[True, True])
    assert homology(localized.matrix(missing_only=True)) == (1, ())
    localized.blowup((0, 1))
    assert reverse_missing_blowups(localized) == sp.Matrix([[1, 1], [1, 1]])
    assert homology(localized.matrix(missing_only=True)) == (1, ())


def lattice_replay() -> tuple[int, int]:
    kinds: set[tuple[bool, ...]] = set()
    blowups = 0
    for seed in range(64):
        rng = Random(seed)
        graph, oracle = Plumbing(), DivisorOracle()
        for step in range(1 + seed % 16):
            if rng.randrange(2) and graph.edges:
                center = rng.choice(sorted(graph.edges))
            else:
                center = (rng.randrange(len(graph.weights)),)
            kinds.add(tuple(sorted(graph.missing[i] for i in center)))
            graph.blowup(center)
            oracle.blowup(center)
            assert graph.matrix() == oracle.matrix(), (seed, step, center)
            assert graph.missing == [m > 0 for m in oracle.multiplicities]
            oracle.check_total_transform()
            blowups += 1
        assert reverse_missing_blowups(graph) == sp.Matrix([[1]])
        assert homology(graph.matrix(missing_only=True)) == (0, ())
        assert homology(graph.matrix()) == (1, ())
    assert kinds == {(False,), (True,), (False, False),
                     (False, True), (True, True)}
    return 64, blowups


if __name__ == "__main__":
    controls()
    sequences, blowups = lattice_replay()
    print(f"PASS: identity, mixed-crossing mutation, localized negative control; "
          f"{sequences} sequences, {blowups} exact blowups, all five label types.")
    print(f"Oracle: divisor classes and total-transform multiplicities; "
          f"SymPy {sp.__version__}.")
    print("Scope: marking and plumbing arithmetic only; no general sphere "
          "recognition, algebraization, independent proof review, or JC2 closure.")
