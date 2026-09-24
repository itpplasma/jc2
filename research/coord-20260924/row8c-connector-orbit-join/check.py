#!/usr/bin/env python3
"""Exact small permutation checks for the row-8c equality-pattern packet."""
from collections import Counter, deque
from itertools import permutations

N = 7
ID = tuple(range(N))

# Right action: product(a,b) applies a first and then b.
def product(a, b):
    return tuple(b[a[i]] for i in range(N))

def inverse(p):
    q = [0] * N
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)

def power(p, k):
    out = ID
    for _ in range(k):
        out = product(out, p)
    return out

def cycles(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen:
            continue
        j, cyc = i, []
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = p[j]
        out.append(tuple(cyc))
    return out

def nontrivial_type(p):
    return tuple(sorted((len(c) for c in cycles(p) if len(c) > 1), reverse=True))

def orbit_bfs(gens):
    unseen, result = set(range(N)), []
    gens = tuple(gens) + tuple(inverse(g) for g in gens)
    while unseen:
        seed, seen, queue = min(unseen), set(), deque()
        seen.add(seed)
        queue.append(seed)
        while queue:
            x = queue.popleft()
            for g in gens:
                y = g[x]
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        result.append(frozenset(seen))
        unseen -= seen
    return frozenset(result)

def orbit_union_find(gens):
    # Independent orbit oracle: union points in each generator cycle.
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        x, y = find(x), find(y)
        if x != y:
            parent[y] = x
    for g in gens:
        for cyc in cycles(g):
            for x in cyc[1:]:
                union(cyc[0], x)
    groups = {}
    for x in range(N):
        groups.setdefault(find(x), set()).add(x)
    return frozenset(frozenset(s) for s in groups.values())

def from_cycles(*parts):
    p = list(range(N))
    for cyc in parts:
        for x, y in zip(cyc, cyc[1:] + cyc[:1]):
            p[x - 1] = y - 1
    return tuple(p)

def order(p):
    out = ID
    for k in range(1, 10000):
        out = product(out, p)
        if out == ID:
            return k
    raise AssertionError("order bound exceeded")

def defect(a, b, k):
    d = product(a, b)
    h = power(d, 2 * k + 1)
    blocks = cycles(h)
    owner = {x: j for j, block in enumerate(blocks) for x in block}
    x = product(power(d, k), a)
    for p in (a, d, x):
        assert all(len({owner[p[y]] for y in block}) == 1 for block in blocks)
    def induced(p):
        return tuple(owner[p[block[0]]] for block in blocks)
    a0, c0 = induced(a), induced(d)
    x0 = induced(x)
    return len(cycles(x0)) + 1 - len(cycles(a0)) - len(cycles(c0)), order(d), len(blocks)

# Saturated explicit T(2,7) connector pattern.
a = from_cycles((1, 2, 3), (4, 5, 6))
b = from_cycles((2, 4, 7), (3, 5, 6))
d = product(a, b)
h = power(d, 3)
assert nontrivial_type(a) == nontrivial_type(b) == (3, 3)
assert product(power(d, 3), a) == product(b, power(d, 3))
assert product(product(h, a), inverse(h)) == b
assert orbit_bfs((a,)) == orbit_union_find((a,))
assert len(orbit_bfs((a,))) == 3
assert orbit_bfs((a, b)) == orbit_union_find((a, b))
assert len(orbit_bfs((a, b))) == 1
assert defect(a, b, 3) == (2, 7, 7)
print("explicit pair: (3,3,1) meridians; T(2,7) relation PASS")
print("independent orbit oracles: selected has 3 orbits; augmented is transitive")
print("connector conjugator: h=(ab)^3; odd-orbit parity defect=2")

# Bounded falsifier: all b of type (3,3,1), with a fixed by conjugacy;
# relation exponent k is tested modulo ord(ab), the exact period.
b_candidates = [p for p in permutations(range(N)) if nontrivial_type(p) == (3, 3)]
counts, hits = Counter(), []
for q in b_candidates:
    if orbit_bfs((a, q)) != orbit_union_find((a, q)):
        raise AssertionError("orbit oracles disagree")
    if len(orbit_bfs((a, q))) != 1:
        continue
    d_q = product(a, q)
    period = order(d_q)
    for k in range(1, period + 1):
        if product(power(d_q, k), a) != product(q, power(d_q, k)):
            continue
        de, od, blocks = defect(a, q, k)
        counts[(od, blocks, de)] += 1
        hits.append((q, k, od, blocks, de))
assert len(b_candidates) == 280
assert len(hits) == 36
assert set(counts) == {(7, 7, 2)}
assert all(k == 3 and order(product(a, q)) == 7 for q, k, *_ in hits)
print("bounded scan: candidates=280; transitive relation hits=36")
print("all hits: k=3 mod ord(ab)=7; central blocks=7; parity defect=2")
print("scope: falsifier/search only; no source admission or universal theorem")
