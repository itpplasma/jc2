"""Exact connector control; no assertion of curve/Keller realization."""

from itertools import combinations, product


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def generated(gens):
    identity = tuple(range(len(gens[0])))
    seen, pending = {identity}, [identity]
    while pending:
        a = pending.pop()
        for g in gens:
            b = compose(a, g)
            if b not in seen:
                seen.add(b)
                pending.append(b)
    return seen


def fixed(group):
    n = len(next(iter(group)))
    return {i for i in range(n) if all(g[i] == i for g in group)}


def image(p, subset):
    return {p[i] for i in subset}


def main():
    a, b, g = (1, 0, 2), (0, 2, 1), (2, 1, 0)
    s1, s2 = {2}, {0}
    h1, h2 = generated([a]), generated([b])
    assert s1 <= fixed(h1) and s2 <= fixed(h2)
    assert len(generated([a, b])) == 6
    assert not fixed(generated([a, b]))
    counts = [len(s1 & fixed(h1)), len(s2 & fixed(h2))]
    assert counts == [1, 1]
    assert 1 == 1 * (1 - 2) + sum(counts)
    aligned_b = compose(compose(g, b), inverse(g))
    assert aligned_b == a and image(g, s2) == s1
    assert len(generated([a, aligned_b])) == 2
    assert fixed(generated([a, aligned_b])) == s1

    # Independent exhaustive oracle for the finite-set inequality.
    # Enumerate membership patterns, count the intersection directly, and
    # compare it to the bound used by the proof (d<=4, k<=4).
    checked = 0
    for d in range(5):
        omega = set(range(d))
        subsets = [set(c) for n in range(d + 1)
                   for c in combinations(range(d), n)]
        for k in range(1, 5):
            for sets in product(subsets, repeat=k):
                intersection = omega.intersection(*sets)
                bound = sum(map(len, sets)) - (k - 1) * d
                assert len(intersection) >= bound
                if sum(map(len, sets)) == (k - 1) * d + 1:
                    assert intersection
                checked += 1
    print("PASS: S3 arbitrary connectors generate; aligned connectors do not")
    print(f"PASS: independent finite-set checks, {checked} configurations")
    print("SCOPE: exact finite controls; no geometric source realization")


if __name__ == "__main__":
    main()
