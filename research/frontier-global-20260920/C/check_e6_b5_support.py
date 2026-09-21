from itertools import permutations, combinations, combinations_with_replacement
from math import comb


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def commute(p, q):
    return compose(p, q) == compose(q, p)


def braid(p, q):
    return compose(compose(p, q), p) == compose(compose(q, p), q)


for size in (3, 4):
    perms = list(permutations(range(size)))
    singleton_triples = 0
    candidates = 0
    extensions = 0
    for a in perms:
        for b in perms:
            if not braid(a, b):
                continue
            for c in perms:
                if not commute(a, c) or not braid(b, c):
                    continue
                common = [i for i in range(size)
                          if a[i] != i and b[i] != i and c[i] != i]
                if len(common) != 1:
                    continue
                singleton_triples += 1
                x = common[0]
                for d in perms:
                    if d[x] != x or not commute(d, a) or not commute(d, b):
                        continue
                    candidates += 1
                    if braid(c, d):
                        extensions += 1
    assert singleton_triples > 0 and candidates > 0 and extensions == 0
    print(f'S{size}: singleton B4 triples={singleton_triples}; '
          f'fourth-generator candidates={candidates}; B5 extensions={extensions}')

# Only failed patterns of size >=3 contribute positive T. Enumerate the
# entire positive-weight budget T=2 independently of any permutation action.
positive = [frozenset(p) for k in (3, 4) for p in combinations(range(1, 5), k)]
windows = [frozenset((1, 2, 3)), frozenset((2, 3, 4))]
solutions = []
for count in range(1, 3):
    for patterns in combinations_with_replacement(positive, count):
        if sum(comb(len(p)-1, 2) for p in patterns) != 2:
            continue
        if all(sum(w <= p for p in patterns) == 1 for w in windows):
            solutions.append(patterns)
assert solutions == [(windows[0], windows[1])]
print('T=2, c123=c234=1: unique positive-weight multiset = {123,234}')
print('All finite controls PASS; the universal proof is separate.')
