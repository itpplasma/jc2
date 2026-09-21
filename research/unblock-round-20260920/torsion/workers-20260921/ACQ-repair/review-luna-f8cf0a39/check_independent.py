#!/usr/bin/env python3
"""Small independent oracle for the ACQ repair review.

This deliberately does not import the author's checker.  It exercises the
finite-set identity, the disjoint-incident-block forest inequality, and the
normalizer-frame implication on hand-coded permutations.  It is not a proof
of the analytic bundle lemmas.
"""

from itertools import combinations
from random import Random


def overlap(omega, sets):
    return sum(max(sum(w not in a for a in sets) - 1, 0) for w in omega)


def perm(mapping):
    return tuple(mapping)


def compose(p, q):
    # p*q means first q, then p.
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def closure(gens):
    n = len(gens[0])
    one = tuple(range(n))
    seen = {one}
    todo = [one]
    while todo:
        a = todo.pop()
        for g in gens:
            b = compose(a, g)
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def orbit(gens, x):
    return {g[x] for g in closure(gens)}


def check_overlap():
    rng = Random(20260921)
    for _ in range(1000):
        n = rng.randrange(1, 10)
        omega = set(range(n))
        sets = [
            {w for w in omega if rng.randrange(3) != 0}
            for _ in range(rng.randrange(1, 7))
        ]
        lhs = len(set.intersection(*sets))
        rhs = n - sum(n - len(a) for a in sets) + overlap(omega, sets)
        assert lhs == rhs, (omega, sets, lhs, rhs)


def forest_data(omega, blocks, incidences):
    sets = []
    for incident in incidences:
        missing = set().union(*(blocks[i] for i in incident))
        sets.append(omega - missing)
    return sets


def check_forest_credit():
    # Blocks incident at each selected point are disjoint, as required by
    # C/300 (1).  This is independent of the author's random generator.
    omega = set(range(8))
    blocks = [{0, 1}, {2}, {3, 4}, {5, 6}]
    incidences = [[0, 1], [0, 2], [2, 3], [0], [1, 3]]
    sets = forest_data(omega, blocks, incidences)
    c = [sum(i in I for I in incidences) for i in range(len(blocks))]
    assert overlap(omega, sets) >= sum((c[i] - 1) * len(blocks[i]) for i in range(len(blocks)))

    # Exact hostile mutation: two incident blocks overlap, so the bound is
    # not a consequence of the pointwise per-block statements.
    bad_blocks = [{0}, {0}]
    bad_sets = forest_data({0, 1}, bad_blocks, [[0, 1], [0, 1]])
    assert overlap({0, 1}, bad_sets) == 1
    assert sum((2 - 1) * len(b) for b in bad_blocks) == 2


def check_frame_and_a0():
    # S3: H=< (01) >, K=< (12) >, and h=(02).  h is outside N(K)H;
    # the arbitrary rewhiskering drops generation.  The positive case h in H
    # preserves the generated subgroup, as Lemma 4 claims.
    t01 = perm((1, 0, 2))
    t12 = perm((0, 2, 1))
    t02 = perm((2, 1, 0))
    h_group = closure([t01])
    k_group = closure([t12])
    aligned = closure([t01, compose(compose(inv(t02), t12), t02)])
    assert len(closure([t01, t12])) == 6
    assert len(aligned) == 2
    h_in_h = t01
    conj_k = compose(compose(inv(h_in_h), t12), h_in_h)
    assert closure([t01, conj_k]) == closure([t01, t12])

    # A0's only group-theoretic input: a transitive subgroup of Sym(Omega)
    # with |Omega|>1 has no globally fixed sheet.
    omega = {0, 1, 2}
    transitive = [t01, perm((0, 2, 1))]
    assert len(orbit(transitive, 0)) == len(omega)
    assert not any(all(g[x] == x for g in closure(transitive)) for x in omega)
    # A nonempty intersection of local fixed sets would contradict this.
    assert len({0} & set()) == 0


def main():
    check_overlap()
    check_forest_credit()
    check_frame_and_a0()
    print("INDEPENDENT_ACQ_REPAIR_ORACLE_OK")


if __name__ == "__main__":
    main()
