#!/usr/bin/env python3
"""Exact finite checks for the target-group marked-monodromy countermodel."""
from collections import Counter, deque

P = 3
L = 24
N = P * P
DEG = N * L


def idx(x, y, s):
    return ((x % P) * P + (y % P)) * L + s


def trans(dx, dy):
    return [idx(i // (P * L), (i // L) % P, i % L)
            for i in range(DEG)] if (dx, dy) == (0, 0) else [
        idx((i // (P * L)) + dx, ((i // L) % P) + dy, i % L)
        for i in range(DEG)]


def from_cycles(*cycles):
    p = list(range(L))
    for cyc in cycles:
        cyc = [x - 1 for x in cyc]
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


A = from_cycles((1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12),
                (13, 14, 15), (16, 17, 18), (19, 20, 21), (22, 23, 24))
B = from_cycles((1, 23, 24), (2, 3, 4), (5, 6, 7), (8, 9, 10),
                (11, 12, 13), (14, 15, 16), (17, 18, 19), (20, 21, 22))


def lift(T, perm):
    out = []
    for i in range(DEG):
        x, y, s = i // (P * L), (i // L) % P, i % L
        u, v = T(x, y)
        out.append(idx(u, v, perm[s]))
    return out


def T0(x, y):
    return (x - y, y)


def Tm(x, y):
    return (x, x + y)


def comp(f, g):
    """Function composition f after g (rightmost map acts first)."""
    return [f[g[i]] for i in range(len(f))]


def inv(f):
    g = [0] * len(f)
    for i, j in enumerate(f):
        g[j] = i
    return g


def power(f, n):
    q = list(range(len(f)))
    if n < 0:
        f, n = inv(f), -n
    for _ in range(n):
        q = comp(f, q)
    return q


def cycles(p, subset=None):
    allowed = set(range(len(p))) if subset is None else set(subset)
    seen, sizes = set(), []
    for start in sorted(allowed):
        if start in seen:
            continue
        cur, size = start, 0
        while cur not in seen:
            assert cur in allowed
            seen.add(cur)
            size += 1
            cur = p[cur]
        sizes.append(size)
    return Counter(sizes)


def cycle_containing_least(p, subset):
    """Return the 1-based cycle containing the least label in a subset."""
    start = min(subset)
    out, cur = [], start
    while cur not in out:
        out.append(cur)
        cur = p[cur]
    assert cur == start and len(out) == 3 and set(out) <= set(subset)
    return tuple(x + 1 for x in out)


def orbit(gens, start, universe):
    gens = gens + [inv(g) for g in gens]
    seen, todo = {start}, deque([start])
    while todo:
        x = todo.popleft()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def partition(gens):
    rest, out = set(range(DEG)), []
    while rest:
        o = orbit(gens, min(rest), DEG)
        out.append(o)
        rest -= o
    return sorted(out, key=len)


a, b = trans(1, 0), trans(0, 1)
g0, gm = lift(T0, A), lift(Tm, B)
assert len(orbit([A, B], 0, L)) == L
assert comp(g0, comp(a, inv(g0))) == a
assert comp(g0, comp(b, inv(g0))) == comp(b, inv(a))
assert comp(gm, comp(a, inv(gm))) == comp(a, b)
assert comp(gm, comp(b, inv(gm))) == b
assert comp(g0, comp(gm, g0)) != comp(gm, comp(g0, gm))
assert comp(power(g0, 3), list(range(DEG))) == list(range(DEG))
assert comp(power(gm, 3), list(range(DEG))) == list(range(DEG))

full = partition([a, b, g0, gm])
sub = partition([g0, gm])
assert list(map(len, full)) == [DEG]
assert list(map(len, sub)) == [24, 96, 96]
O24 = orbit([g0, gm], idx(0, 0, 0), DEG)
O96a = orbit([g0, gm], idx(0, 1, 0), DEG)
O96b = orbit([g0, gm], idx(0, 1, 1), DEG)
assert [len(O24), len(O96a), len(O96b)] == [24, 96, 96]

# The two prime-partition annotations use explicit sheet cycles. They are
# target-group consistency choices, not source-normalizer identifications.
root_words = [g0, g0, power(g0, 2), gm, gm, gm, gm]
partition_equal = [cycle_containing_least(p, O24) for p in root_words]
partition_distinct = ([cycle_containing_least(p, O24) for p in root_words[:3]]
                      + [cycle_containing_least(p, O96a)
                         for p in root_words[3:]])
assert O24.isdisjoint(O96a) and O24.isdisjoint(O96b) and O96a.isdisjoint(O96b)

branches = [g0, g0, power(g0, 2), gm, gm, gm, gm]
summary = []
for oi, O in enumerate(sub):
    branch_types = [cycles(g, O) for g in branches]
    assert all(t == Counter({3: len(O) // 3}) for t in branch_types)
    product = list(range(DEG))
    for g in branches:
        product = comp(g, product)
    infinity = inv(product)
    inf_type = cycles(infinity, O)
    R = sum(len(O) - sum(t.values()) for t in branch_types)
    R += len(O) - sum(inf_type.values())
    two_g_minus_two = -2 * len(O) + R
    assert two_g_minus_two >= -2 and two_g_minus_two % 2 == 0
    summary.append({"orbit": oi + 1, "degree": len(O),
                    "finite_cycle_type": dict(branch_types[0]),
                    "infinity_cycle_type": dict(inf_type),
                    "ramification_total": R,
                    "genus": 1 + two_g_minus_two // 2})

wit = idx(0, 0, 1)  # N-origin, L-label 2 (labels are 1-based in the text).
print({"degree": DEG, "full_action_orbits": list(map(len, full)),
       "nodal_subgroup_orbits": list(map(len, sub)),
       "orbit_seeds_one_based": [((0, 0), 1), ((0, 1), 1), ((0, 1), 2)],
       "B0_eq_B1_selected_cycles": partition_equal,
       "B0_ne_B1_selected_cycles": partition_distinct,
       "gamma0_type": dict(cycles(g0)), "gamma_minus_type": dict(cycles(gm)),
       "branch_orbit_summaries": summary,
       "braid_witness_start_label": 2,
       "gamma0_gamma_minus_gamma0_image": comp(g0, comp(gm, g0))[wit] + 1,
       "gamma_minus_gamma0_gamma_minus_image": comp(gm, comp(g0, gm))[wit] + 1})
