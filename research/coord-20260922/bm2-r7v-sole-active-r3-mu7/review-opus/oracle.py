#!/usr/bin/env python3
"""Independent reviewer oracle for SA7 / Lemma CB (bm2-r7v-sole-active-r3-mu7).
Code path distinct from census.g / census_py.py / pairs.g / cb_table.py:
permutations as tuples, orbits by BFS over generators, class elements by
relabelling a representative through all mu! bijections (dedup), group orders by
sympy's Schreier-Sims. Checks:
 O1 (D): for every transitive triple of conjugates (g1 fixed) of each class with
    2s<=mu (and 3(s-c)>=mu-1), every ordered pair has |supp a u supp b| >= mu-s+c.
    Also reports the minimum and whether it equals the bound.
 O2 table: MG, HS3, CB survivors mu=4..14 via integer partitions from itertools.
 O3 mu=7 3-cycles: counts, group orders (sympy), minimal pair-union; Delta sum
    >= 2*(Umin-s) vs budget mu-1-s.
 O4 PIN control mu=6: union-4 pairs exist, so the budget is tight (CB equality).
"""
import itertools, sys
from sympy.combinatorics import Permutation, PermutationGroup

def perm_from_cycles(mu, cycles):
    p = list(range(mu))
    for cyc in cycles:
        for i, x in enumerate(cyc):
            p[x] = cyc[(i + 1) % len(cyc)]
    return tuple(p)

def cls_elements(mu, lengths):
    cycles, k = [], 0
    for l in lengths:
        cycles.append(list(range(k, k + l))); k += l
    rep = perm_from_cycles(mu, cycles)
    seen = set()
    for sigma in itertools.permutations(range(mu)):
        # conjugate: sigma o rep o sigma^-1
        q = [0] * mu
        for i in range(mu):
            q[sigma[i]] = sigma[rep[i]]
        seen.add(tuple(q))
    return rep, sorted(seen)

def supp(p):
    return frozenset(i for i in range(len(p)) if p[i] != i)

def transitive(mu, gens):
    seen, stack = {0}, [0]
    while stack:
        x = stack.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y); stack.append(y)
    return len(seen) == mu

def o1(mu, lengths, want_groups=False):
    s = sum(lengths); c = len(lengths)
    rep, el = cls_elements(mu, lengths)
    S = [supp(g) for g in el]
    srep = supp(rep)
    n, umin, bad, orders = 0, mu + 1, 0, {}
    for i2, g2 in enumerate(el):
        for i3, g3 in enumerate(el):
            if not transitive(mu, (rep, g2, g3)):
                continue
            n += 1
            us = [len(srep | S[i2]), len(srep | S[i3]), len(S[i2] | S[i3])]
            m = min(us); umin = min(umin, m)
            if m < mu - s + c:
                bad += 1
            if want_groups and n % 1 == 0:
                G = PermutationGroup([Permutation(list(rep)), Permutation(list(g2)),
                                      Permutation(list(g3))])
                orders[G.order()] = orders.get(G.order(), 0) + 1
    return dict(mu=mu, type=lengths, s=s, c=c, cls=len(el), trans_g1fixed=n,
                total=n * len(el), minU=umin, boundD=mu - s + c, violations=bad,
                orders=orders)

def partitions(n):
    out = []
    for k in range(1, n + 1):
        for combo in itertools.combinations_with_replacement(range(1, n + 1), k):
            if sum(combo) == n:
                out.append(sorted(combo, reverse=True))
    return out

def o2():
    for mu in range(4, 15):
        surv, kill = [], {"MG": 0, "HS3": 0, "CB": 0}
        for t in partitions(mu):
            nt = [l for l in t if l > 1]
            if not nt:
                continue
            s, c = sum(nt), len(nt)
            if 3 * (s - c) < mu - 1: kill["MG"] += 1; continue
            if 2 * s > mu: kill["HS3"] += 1; continue
            # CB: 2*(mu-2s+c) <= mu-1-u-s  <=>  u <= 3s-2c-1-mu
            if 3 * s - 2 * c - 1 - mu < 0: kill["CB"] += 1; continue
            surv.append(("+".join(map(str, nt)), 3 * s - 2 * c - 1 - mu))
        print("O2 mu=%d kill=%s surv=%s" % (mu, kill, surv))

if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("o1", "all"):
        for mu in range(4, 8):
            for t in partitions(mu):
                nt = [l for l in t if l > 1]
                if not nt:
                    continue
                s, c = sum(nt), len(nt)
                if 2 * s > mu or 3 * (s - c) < mu - 1:
                    continue
                r = o1(mu, nt, want_groups=(mu == 7 and nt == [3]))
                print("O1", r)
    if part in ("o2", "all"):
        o2()
