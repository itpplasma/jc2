"""Cross-model exact check for the same-tube fixed-sheet consumer (C/284--285).

Independent of check_heavy_r1_tube_frame.py: it enumerates permutation
SUBGROUPS of S_mu (not membership patterns) and tests the consumer theorem
at the permutation level, then exhibits controls that isolate which
hypothesis excludes each failure mode. Finite controls only; nothing here
constructs a curve, a source, or a Keller map.
"""

from itertools import combinations, permutations, product


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def closure(gens, n):
    identity = tuple(range(n))
    seen, pending = {identity}, [identity]
    while pending:
        a = pending.pop()
        for g in gens:
            b = compose(a, g)
            if b not in seen:
                seen.add(b)
                pending.append(b)
    return frozenset(seen)


def all_subgroups(n):
    perms = list(permutations(range(n)))
    subs = set()
    for g in perms:
        subs.add(closure([g], n))
    for g, h in combinations(perms, 2):
        subs.add(closure([g, h], n))
    return sorted(subs, key=len)


def fixed(group, n):
    return frozenset(i for i in range(n) if all(g[i] == i for g in group))


def transitive(group, n):
    orbit = {0}
    pending = [0]
    while pending:
        a = pending.pop()
        for g in group:
            if g[a] not in orbit:
                orbit.add(g[a])
                pending.append(g[a])
    return len(orbit) == n


def joint(groups, n):
    return closure([g for grp in groups for g in grp], n)


def oracle_a():
    """Consumer theorem at permutation level, all subgroups, mu<=4, k<=3."""
    checked = satisfied = 0
    for n in (2, 3, 4):
        subs = all_subgroups(n)
        fix = {s: fixed(s, n) for s in subs}
        for k in (1, 2, 3):
            if n == 4 and k == 3:
                subs_k = [s for s in subs if len(s) <= 8]
            else:
                subs_k = subs
            for groups in product(subs_k, repeat=k):
                for r in range(n + 1):
                    for rset in combinations(range(n), r):
                        rset = frozenset(rset)
                        tees = [rset & fix[s] for s in groups]
                        checked += 1
                        if sum(map(len, tees)) != (k - 1) * r + 1:
                            continue
                        satisfied += 1
                        common = frozenset.intersection(rset, *tees)
                        assert common, (n, k, groups, rset)
                        assert not transitive(joint(groups, n), n)
    return checked, satisfied


def control_b():
    """Packet S3 control: distinct retained sets per local group."""
    a, b = (1, 0, 2), (0, 2, 1)
    s1, s2 = {2}, {0}
    k1, k2 = closure([a], 3), closure([b], 3)
    assert len(s1 & fixed(k1, 3)) + len(s2 & fixed(k2, 3)) == 1 * 1 + 1
    assert transitive(joint([k1, k2], 3), 3)
    assert not (s1 & s2)
    # With ONE common R every subset fails the count (k=2, d=|R|).
    for r in range(4):
        for rset in combinations(range(3), r):
            rset = frozenset(rset)
            total = len(rset & fixed(k1, 3)) + len(rset & fixed(k2, 3))
            assert total != r + 1, rset
    return "no single R satisfies sum n_i = d+1 for <(01)>,<(12)> in S3"


def control_c():
    """Node excess: (L) fails, Euler identity holds, no common fixed sheet."""
    n, mu, N, k = 3, 3, 1, 2
    rset = frozenset({0, 2})
    d = len(rset)
    k1, k2 = closure([(1, 0, 2)], n), closure([(0, 2, 1)], n)
    r1 = r2 = rset                    # node branch retained sets coincide
    node_group = closure([tuple(range(n))], n)  # both meridians trivial
    assert r1 <= fixed(node_group, n) and r2 <= fixed(node_group, n)
    n_node = len(r1 & r2 & fixed(node_group, n))
    n_i = [len(rset & fixed(k1, n)), len(rset & fixed(k2, n))]
    euler = mu * N + d * (1 - 2 * N - k) + n_node + sum(n_i)
    assert euler == 1, euler
    assert n_node != 2 * d - mu                 # exact cancellation fails
    assert (r1 | r2) != frozenset(range(n))     # C/126 (L) violated
    assert transitive(joint([k1, k2], n), n)
    assert not (rset & fixed(k1, n) & fixed(k2, n))
    return f"n_node={n_node} > 2d-mu={2*d-mu}; (L) violated; S3 transitive"


def control_d():
    """Node shortcut: crossing the node complement does not carry R_1 to R_2."""
    r1, r2 = frozenset({0, 1}), frozenset({1, 2})
    assert (r1 | r2) == frozenset(range(3)) and len(r1 & r2) == 2 * 2 - 3
    identity_transport = r1
    assert identity_transport != r2
    return "R_1={0,1} transported through node complement is not R_2={1,2}"


def control_e():
    """Genus/places: sum n_i = 1+(k-1)d-(mu-d)(2g+p-1); A1 is load-bearing."""
    for mu, d, N, k, g, p in product(range(1, 6), range(0, 6), range(3),
                                     range(1, 4), range(2), range(1, 3)):
        if d > mu:
            continue
        chi_co = 2 - 2 * g - p - 2 * N - k
        chi_v = 1 - (2 - 2 * g - p - N)
        lhs = 1 - (mu * chi_v + d * chi_co + N * (2 * d - mu))
        assert lhs == 1 + (k - 1) * d - (mu - d) * (2 * g + p - 1)
    # p=2 (two places at infinity): count holds, S3 transitive, no fixed sheet
    k1, k2 = closure([(1, 0, 2)], 3), closure([(0, 2, 1)], 3)
    rset = frozenset({0, 2})
    total = len(rset & fixed(k1, 3)) + len(rset & fixed(k2, 3))
    assert total == 1 + (2 - 1) * 2 - (3 - 2) * (0 + 2 - 1)
    assert transitive(joint([k1, k2], 3), 3)
    assert not (rset & fixed(k1, 3) & fixed(k2, 3))
    return "p=2 profile admits transitive generation with the count satisfied"


def main():
    checked, satisfied = oracle_a()
    print(f"PASS A: subgroup oracle, {checked} configurations, "
          f"{satisfied} satisfy the source-Euler count, all have a common "
          f"fixed retained sheet and intransitive joint image")
    print("PASS B:", control_b())
    print("PASS C:", control_c())
    print("PASS D:", control_d())
    print("PASS E:", control_e())
    print("SCOPE: finite permutation controls; no geometric realization")


if __name__ == "__main__":
    main()
