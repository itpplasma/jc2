#!/usr/bin/env python3
"""Bounded independent permutation/lift checks for the normal-closure control.

The universal proof is in the companion note. No curve or source realization
is asserted by this script. Only the standard library is needed.
"""

from itertools import permutations
from math import factorial


def compose(a, b):
    """Rightmost permutation first, with zero-based images."""
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def parity(a):
    return sum(a[i] > a[j] for i in range(len(a))
               for j in range(i + 1, len(a))) % 2


def cycle(n, entries):
    a = list(range(n))
    for x, y in zip(entries, entries[1:] + entries[:1]):
        a[x] = y
    return tuple(a)


def generated(gens, n):
    unit = tuple(range(n))
    gens = set(gens) | {inverse(g) for g in gens}
    seen, queue = {unit}, [unit]
    for a in queue:
        for b in gens:
            c = compose(a, b)
            if c not in seen:
                seen.add(c)
                queue.append(c)
    return seen


def conjugate(a, b):
    return compose(compose(a, b), inverse(a))


def commutator(a, b):
    return compose(compose(compose(a, b), inverse(a)), inverse(b))


def lift_product(a, b):
    return compose(a[0], b[0]), a[1] + b[1]


def lift_inverse(a):
    return inverse(a[0]), -a[1]


def lift_power(a, k):
    if k < 0:
        return lift_power(lift_inverse(a), -k)
    result = (tuple(range(len(a[0]))), 0)
    for _ in range(k):
        result = lift_product(result, a)
    return result


def belongs(a):
    return parity(a[0]) == a[1] % 2


def fixed(group, n):
    return {i for i in range(n) if all(g[i] == i for g in group)}


def invariant(subset, group):
    return all({g[i] for i in subset} == subset for g in group)


def orbit_count(subset, group):
    assert invariant(subset, group)
    unseen, count = set(subset), 0
    while unseen:
        i = next(iter(unseen))
        unseen -= {g[i] for g in group}
        count += 1
    return count


def check(n):
    unit = tuple(range(n))
    symmetric = set(permutations(range(n)))
    alternating = {g for g in symmetric if parity(g) == 0}
    stabilizer = {g for g in symmetric if g[n - 1] == n - 1}
    stabilizer_derived = {g for g in stabilizer if parity(g) == 0}
    tau = cycle(n, [0, 1])
    beta = cycle(n, list(range(n - 1)))
    alpha = compose(tau, beta)
    m = (tau, 1)
    p, q = n - 2, n - 1
    u, v = (alpha, q), (beta, p)

    # Explicit sets are an independent oracle for the generated subgroups.
    adjacent = [cycle(n, [i, i + 1]) for i in range(n - 1)]
    assert generated(adjacent, n) == symmetric
    assert generated(adjacent[:-1], n) == stabilizer
    assert generated([alpha, beta], n) == stabilizer
    assert len(stabilizer) == factorial(n - 1)
    assert {g[0] for g in symmetric} == set(range(n))

    # C4: H-conjugates of the retained meridian have all H permutations;
    # m^2 supplies the whole even-integer kernel in the infinite lift.
    normal_meridians = {conjugate(g, tau) for g in stabilizer}
    assert generated(normal_meridians, n) == stabilizer
    assert lift_power(m, 2) == (unit, 2)
    for g in stabilizer:
        lifted_g = (g, parity(g))
        conjugate_lift = lift_product(
            lift_product(lifted_g, m), lift_inverse(lifted_g))
        assert conjugate_lift == (conjugate(g, tau), 1)

    # Derived groups and normal local-commutator closure are computed by
    # subgroup closure, then compared to parity-defined sets.
    comms_g = {commutator(a, b) for a in adjacent for b in adjacent}
    comms_h = {commutator(a, b) for a in adjacent[:-1]
               for b in adjacent[:-1]}
    assert generated(comms_g, n) == alternating
    assert generated(comms_h, n) == stabilizer_derived
    three_cycle = commutator(adjacent[0], adjacent[1])
    normal_local_comms = {conjugate(g, three_cycle) for g in symmetric}
    assert generated(normal_local_comms, n) == alternating

    # Literal integer relations, not just a finite or parity quotient.
    assert belongs(u) and belongs(v) and belongs(m)
    assert lift_power(u, p) == (unit, p * q) == lift_power(v, q)
    meridian = lift_product(u, lift_inverse(v))
    longitude = lift_product(lift_power(u, p), lift_power(m, -p * q))
    assert meridian == m
    assert longitude == (unit, 0)

    # Same peripheral frame and all stated source-count tests.
    peripheral = generated([tau], n)
    retained = {n - 1}
    assert invariant(retained, peripheral)
    assert retained <= fixed(peripheral, n)
    assert orbit_count(retained, peripheral) == 1
    assert fixed(stabilizer, n) == retained
    d = len(retained)
    n_local = len(retained & fixed(stabilizer, n))
    nodes, unibranch = 0, 1
    euler = n * nodes + d * (1 - 2 * nodes - unibranch) + n_local
    assert euler == 1
    assert n_local == (unibranch - 1) * d + 1
    assert stabilizer != symmetric
    assert all({conjugate(g, h) for h in stabilizer} == stabilizer
               for g in peripheral)

    # Deliberate mutations: each dropped distinction must be detected.
    assert generated([tau], n) != stabilizer  # ordinary vs normal in C4
    assert generated([unit], n) != alternating  # cyclic local K is too small
    assert not invariant(retained, symmetric)  # arbitrary rewhiskering
    assert orbit_count(fixed(peripheral, n), peripheral) != 1
    bad_u = (alpha, q + 2)
    assert lift_power(bad_u, p) != lift_power(v, q)
    assert lift_product(u, v) != m
    bad_longitude = lift_product(lift_power(u, p),
                                 lift_power(m, -p * q + 2))
    assert bad_longitude != (unit, 0)
    print(f"PASS n={n}: C1/C2/C3P/C4, Euler, local peripheral map, "
          f"normal commutator closure; |Gperm|={len(symmetric)}, "
          f"|Kperm|={len(stabilizer)}; 7 mutation controls")


if __name__ == "__main__":
    for degree in (4, 5, 6):
        check(degree)
    print("Scope: abstract marked-group tests only; no plane realization.")
