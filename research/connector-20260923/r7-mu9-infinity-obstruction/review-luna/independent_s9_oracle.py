#!/usr/bin/env python3
"""Exact S9 check of the 6a splice lemma, normalizing a=(0 1 2 3).
Permutations are tuples; products act left-to-right, as in the frozen proof packet.
Conjugacy lets us fix a. No code or filtering from the author's other censuses is used.
"""
from itertools import combinations, permutations
N = 9
ID = tuple(range(N))

def cyc(c):
    p = list(range(N))
    for i, x in enumerate(c):
        p[x] = c[(i + 1) % len(c)]
    return tuple(p)

def compose_lr(p, q):
    return tuple(q[p[x]] for x in range(N))

def order(p):
    out = 1
    seen = [False] * N
    for x in range(N):
        if not seen[x]:
            y, k = x, 0
            while not seen[y]:
                seen[y] = True
                y = p[y]
                k += 1
            out = out * k // __import__('math').gcd(out, k)
    return out

def support(p):
    return {x for x in range(N) if p[x] != x}

def cycles_type(p):
    seen = [False] * N
    ls = []
    for x in range(N):
        if not seen[x]:
            y, k = x, 0
            while not seen[y]:
                seen[y] = True
                y = p[y]
                k += 1
            if k > 1:
                ls.append(k)
    return tuple(sorted(ls, reverse=True))

def transitive(gs):
    seen, todo = {0}, [0]
    while todo:
        x = todo.pop()
        for g in gs:
            y = g[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen) == N

def four_cycles():
    for S in combinations(range(N), 4):
        x0 = S[0]
        for tail in permutations(S[1:]):
            yield cyc((x0,) + tail)

a = cyc((0, 1, 2, 3))
A = support(a)
cs = list(four_cycles())
b_candidates = []
for b in cs:
    if len(A | support(b)) == 6 and order(compose_lr(a, b)) == 3:
        b_candidates.append(b)

transitive_count = 0
bad = []
for b in b_candidates:
    ab = compose_lr(a, b)
    for c in cs:
        if not transitive((a, b, c)):
            continue
        transitive_count += 1
        typ = cycles_type(compose_lr(ab, c))
        if typ != (6, 3):
            bad.append((b, c, typ))

print(f"four-cycles={len(cs)} b-candidates={len(b_candidates)} transitive-triples={transitive_count}")
print(f"bad-product-types={len(bad)}")
if bad:
    print("first-bad=", bad[0])
    raise SystemExit(1)
