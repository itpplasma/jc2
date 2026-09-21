#!/usr/bin/env python3
"""Independent finite and arithmetic oracle for the cycle-closing audit.

This intentionally does not import the packet checker.  It tests the
same-set/block arithmetic, the low-index exclusions on the displayed finite
actions, the strict 8/3 threshold, and the two numerical calibrations.
"""

from fractions import Fraction


def compose(p, q):
    """Return p after q, using images of points as tuple entries."""
    return tuple(p[q[i]] for i in range(len(p)))


def cycle(n, *cycles):
    p = list(range(n))
    for c in cycles:
        for i, j in zip(c, c[1:] + c[:1]):
            p[i] = j
    return tuple(p)


def generated(n, generators):
    identity = tuple(range(n))
    seen = {identity}
    frontier = [identity]
    while frontier:
        a = frontier.pop()
        for b in generators:
            for c in (compose(a, b), compose(b, a)):
                if c not in seen:
                    seen.add(c)
                    frontier.append(c)
    return seen


def image(p, subset):
    return frozenset(p[i] for i in subset)


def support(p):
    return {i for i, j in enumerate(p) if i != j}


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def stabilizer(group, subset):
    return {g for g in group if image(g, subset) == subset}


def coset_images(group, subset):
    stab = stabilizer(group, subset)
    rest = set(group)
    images = []
    while rest:
        g = next(iter(rest))
        coset = {compose(g, h) for h in stab}
        rest -= coset
        images.append(image(g, subset))
    return images


def assert_true(label, value):
    if not value:
        raise AssertionError(label)


def finite_controls():
    # Same-frame invariant set, and the wrong-frame S5 mutation.
    a = cycle(5, (0, 1))
    b = cycle(5, (2, 3))
    c = cycle(5, (3, 4))
    envelope = generated(5, [a, b, c])
    E = frozenset((0, 1))
    assert_true("same-frame E invariant", all(image(g, E) == E for g in envelope))
    assert_true("same-frame action intransitive", {g[0] for g in envelope} == set(E))
    wrong = cycle(5, (0, 1, 2))
    bad = generated(5, [a, b, compose(compose(wrong, a), inverse(wrong)),
                        compose(compose(wrong, c), inverse(wrong))])
    assert_true("wrong-frame loses E", any(image(g, E) != E for g in bad))
    assert_true("wrong-frame is transitive", {g[0] for g in bad} == set(range(5)))

    # Coset averaging for an index-two cyclic action partitions the carrier.
    six = generated(6, [cycle(6, (0, 1, 2, 3, 4, 5))])
    blocks = coset_images(six, frozenset((0, 2, 4)))
    assert_true("index-two block count", len(blocks) == 2)
    assert_true("index-two exact partition",
                [sum(i in block for block in blocks) for i in range(6)] == [1] * 6)

    # An index-three block action: a nontrivial block permutation moves two
    # complete blocks, while the original budget allows at most 2e-1 sheets.
    flip = cycle(6, (0, 1))
    swap01 = cycle(6, (0, 2), (1, 3))
    swap12 = cycle(6, (2, 4), (3, 5))
    wreath = generated(6, [flip, swap01, swap12])
    blocks = coset_images(wreath, frozenset((0, 1)))
    assert_true("index-three block count", len(blocks) == 3)
    assert_true("index-three exact partition",
                [sum(i in block for block in blocks) for i in range(6)] == [1] * 6)
    assert_true("block swap moves four sheets", len(support(swap12)) == 4)
    assert_true("source ledger blocks swap", 4 > 6 - 1 - 2)

    # The abstract index-four control is deliberately retained: it prevents
    # promoting the low-index argument to an unsupported universal one.
    s4 = generated(4, [cycle(4, (0, 1)), cycle(4, (1, 2)), cycle(4, (2, 3))])
    four = coset_images(s4, frozenset((0,)))
    assert_true("index-four survives abstract arithmetic", len(four) == 4)


def arithmetic_controls():
    # Exact integer check of the strict threshold.  The delta=0 branch is
    # checked separately because the ratio has no 0/0 ambiguity there.
    for delta in range(1, 31):
        for c in range(1, 121):
            if c > Fraction(8, 3) * delta:
                v = c - 2 * delta
                assert_true("threshold gives positive v", v > 0)
                assert_true("threshold gives index at most three",
                            c // v <= 3)
    for c in range(1, 121):
        assert_true("smooth delta-zero index one", c // c == 1)

    # Deliberate threshold mutation: 5/2 is too weak.  The exact pair
    # (c,delta)=(13,5) passes the mutated premise but has floor(c/v)=4.
    c, delta = 13, 5
    assert_true("mutated threshold countercontrol", c > Fraction(5, 2) * delta)
    assert_true("mutated threshold really leaves index four", c // (c - 2 * delta) == 4)

    # Deliberate H^2-sign mutation: the hostile root-unity calibration has
    # c=5, delta=4 and therefore v=-3, not c+2delta=13.
    c, delta = 5, 4
    assert_true("actual H2 hostile value", c - 2 * delta == -3)
    assert_true("wrong plus-sign mutation detected", c + 2 * delta != c - 2 * delta)

    # For a reduced curve whose normalization branches are smooth, every
    # pairwise branch intersection I contributes once at each branch point.
    pairwise_intersections = [1, 2, 3]
    delta = sum(pairwise_intersections)
    assert_true("double-counted H2 correction", 2 * delta == 12)
    assert_true("local formula", 19 - 2 * delta == 7)


def main():
    finite_controls()
    arithmetic_controls()
    print("PASS: independent finite-action, threshold, H2, and mutation oracle")


if __name__ == "__main__":
    main()
