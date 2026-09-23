#!/usr/bin/env python3
"""Independent pure-Python backtracking enumerator for transitive rho: G -> S_mu,
G = <x0,x1,x3 | [x0,x1]=1, [x1,x3]=1, x0 x3 x0 = x3 x0 x3>
(my own ZvK presentation of pi_1(C^2-(CuD_L)), simplified form; see zvk_L.log).
a := rho(x0) (C-meridian), b := rho(x1) (D-meridian), d := rho(x3) (2nd C-meridian, conjugate to a).
K0: a,b nontrivial. K1: every "node" orbit (of <a,b> resp. <b,d>, from the two commuting
relations) is fixed pointwise by one generator and a single cycle under the other.
K2: on every "cusp" orbit (of <a,d>, from the braid relation) the nontrivial a-cycles have one
common length m; excess += |orbit|-m.  K3: supp(a)+supp(b)+excess <= mu-1.
No GAP, no LowIndexSubgroupsFpGroup: this is a from-scratch orbit/cycle-type backtrack.
"""
import sys, itertools
from itertools import permutations as _perms

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def cycle_types_with_fixed(mu, max_supp):
    # all cycle types (as tuples of cycle lengths >=2) with total moved points <= max_supp
    out = []
    for s in range(2, max_supp + 1):
        for p in partitions(s):
            if all(k >= 2 for k in p):
                out.append(p)
    out.append(())  # identity, only used where allowed (b must be nontrivial though)
    return out

def perm_from_cycles(mu, cycles):
    p = list(range(mu))
    for c in cycles:
        for i in range(len(c)):
            p[c[i]] = c[(i+1) % len(c)]
    return tuple(p)

def compose(p, q):  # (p*q)(x) = p(q(x))
    return tuple(p[q[i]] for i in range(len(p)))

def inv(p):
    r = [0]*len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)

def cycles_of(p):
    n = len(p); seen = [False]*n; cs = []
    for i in range(n):
        if not seen[i]:
            c = []; j = i
            while not seen[j]:
                seen[j] = True; c.append(j); j = p[j]
            cs.append(tuple(c))
    return cs

def orbits_of_group(gens, n):
    parent = list(range(n))
    def find(x):
        while parent[x] != x: x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry: parent[rx] = ry
    for g in gens:
        for i in range(n): union(i, g[i])
    orbs = {}
    for i in range(n): orbs.setdefault(find(i), []).append(i)
    return list(orbs.values())

def supp(p): return sum(1 for i, v in enumerate(p) if i != v)

def gen_perms_with_support_on(points, cyc_lengths):
    # all ways to build a permutation moving exactly `points` (a list) into cycles of the given lengths
    n = len(points)
    if sum(cyc_lengths) != n:
        return
    def rec(remaining, lens, acc):
        if not lens:
            if not remaining:
                yield perm_from_cycles(MU, acc)
            return
        L = lens[0]
        first = remaining[0]
        rest = remaining[1:]
        for tail in itertools.permutations(rest, L-1):
            cyc = (first,) + tail
            left = [x for x in rest if x not in cyc]
            yield from rec(left, lens[1:], acc + [cyc])
    yield from rec(points, list(cyc_lengths), [])

MU = None

def try_d(mu, a, b, ta, counts, survivors, cap):
    # d must: commute with b, have cycle type ta, satisfy a d a = d a d.
    # centralizer of b restricts d's support to be b-invariant in structure; brute force
    # over all permutations of cycle type ta supported anywhere (mu small) but require
    # commuting with b (fast check) -- generate candidates via conjugates of a by S_mu
    # restricted to those commuting with b.
    n = mu
    any_transitive_survivor = False
    # d ranges over all permutations of cycle type ta (its support is any sa-subset of [0,n)),
    # restricted (below) to those commuting with b. sa = sum(ta) <= n.
    lengths = list(ta)
    sa = sum(lengths)
    for d_support in itertools.combinations(range(n), sa):
        for pts_split in ordered_set_partitions(list(d_support), lengths):
            d = perm_from_cycles(n, pts_split)
            if compose(d, b) != compose(b, d):
                continue
            if compose(compose(a, d), a) != compose(compose(d, a), d):
                continue
            gens = [a, b, d]
            orbs = orbits_of_group(gens, n)
            if len(orbs) != 1:
                continue
            # K1: node orbits from [a,b] and [b,d]
            ok1 = True
            for (g, h) in ((a, b), (b, d)):
                orbs2 = [o for o in orbits_of_group([g, h], n) if len(o) > 1]
                for O in orbs2:
                    Oset = set(O)
                    g_fixes = all(g[p] == p for p in O)
                    h_fixes = all(h[p] == p for p in O)
                    g_cyc_on_O = [c for c in cycles_of(g) if set(c) <= Oset and len(c) > 1]
                    h_cyc_on_O = [c for c in cycles_of(h) if set(c) <= Oset and len(c) > 1]
                    cond1 = g_fixes and len(h_cyc_on_O) == 1
                    cond2 = h_fixes and len(g_cyc_on_O) == 1
                    if not (cond1 or cond2):
                        ok1 = False
            if not ok1:
                continue
            counts['K1'] += 1
            # K2: cusp orbits from (a,d) braid relation
            ok2 = True; excess = 0
            orbs3 = [o for o in orbits_of_group([a, d], n) if len(o) > 1]
            for O in orbs3:
                Oset = set(O)
                a_cyc_on_O = [len(c) for c in cycles_of(a) if set(c) <= Oset and len(c) > 1]
                lens = set(a_cyc_on_O)
                if len(lens) != 1:
                    ok2 = False
                else:
                    m = lens.pop()
                    excess += len(O) - m
            if not ok2:
                continue
            counts['K2'] += 1
            if supp(a) + supp(b) + excess > mu - 1:
                continue
            counts['K3'] += 1
            if len(survivors) < cap:
                survivors.append((mu, cycles_of(a), cycles_of(b), cycles_of(d), excess))
            any_transitive_survivor = True
    return any_transitive_survivor

def ordered_set_partitions(base, lengths):
    n = len(base)
    if sum(lengths) != n:
        return
    def rec(remaining, lens):
        if not lens:
            if not remaining:
                yield []
            return
        L = lens[0]
        first = remaining[0]
        rest = remaining[1:]
        for tail in itertools.permutations(rest, L - 1):
            cyc = (first,) + tail
            left = [x for x in rest if x not in cyc]
            for more in rec(left, lens[1:]):
                yield [cyc] + more
    yield from rec(base, lengths)

if __name__ == '__main__':
    mu = int(sys.argv[1])
    MU = mu
    counts = {'all':0,'K0':0,'K1':0,'K2':0,'K3':0}
    survivors = []
    max_ab_supp = mu - 1
    a_types = cycle_types_with_fixed(mu, max_ab_supp - 2) if max_ab_supp >= 2 else []
    for ta in a_types:
        sa = sum(ta)
        if sa == 0: continue
        for tb in cycle_types_with_fixed(mu, max_ab_supp - sa):
            sb = sum(tb)
            if sb == 0: continue
            if sa + sb > mu - 1: continue
            a_points = list(range(sa))
            for a in gen_perms_with_support_on(a_points, ta):
                for b_points in itertools.combinations(range(mu), sb):
                    for b in gen_perms_with_support_on(list(b_points), tb):
                        counts['all'] += 1
                        counts['K0'] += 1
                        if counts['all'] % 200000 == 0:
                            print("  progress: all=", counts['all'], "partial counts", counts, flush=True)
                        if compose(a, b) != compose(b, a):
                            continue
                        try_d(mu, a, b, ta, counts, survivors, 200)
    print("mu=", mu, "counts", counts)
    for s in survivors:
        print(" survivor", s)
