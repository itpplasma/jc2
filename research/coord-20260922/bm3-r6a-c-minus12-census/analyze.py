# Post-process li_* output: subgroup / conjugacy-class counts per index, and, at the
# top index, generator permutations, transitivity and whether the image is abelian.
import sys
from itertools import combinations
NC = int(sys.argv[1]); top = int(sys.argv[2]); ng = NC // 2
tabs = []
for line in sys.stdin:
    a = list(map(int, line.split())); n = a[0]
    tabs.append([a[1 + c*NC: 1 + (c+1)*NC] for c in range(n)])
def std(T, base):
    num = {base: 0}; order = [base]; k = 0
    while k < len(order):
        c = order[k]; k += 1
        for col in range(NC):
            d = T[c][col]
            if d not in num: num[d] = len(order); order.append(d)
    return tuple(tuple(num[T[c][col]] for col in range(NC)) for c in order)
def comp(p, q): return tuple(q[p[i]] for i in range(len(p)))
by = {}
for T in tabs:
    # sanity: every relator-derived table is a genuine permutation table
    for col in range(NC):
        assert sorted(T[c][col] for c in range(len(T))) == list(range(len(T)))
    by.setdefault(len(T), []).append(T)
cum = 0
for n in sorted(by):
    cls = {min(std(T, b) for b in range(n)) for T in by[n]}; cum += len(cls)
    print(f"index {n}: subgroups {len(by[n])}, classes {len(cls)}, cumulative {cum}")
    if n == top:
        for T in by[n]:
            P = [tuple(T[c][2*g] for c in range(n)) for g in range(ng)]
            ab = all(comp(p, q) == comp(q, p) for p, q in combinations(P, 2))
            print("  perms", P, "all-equal", len(set(P)) == 1, "abelian", ab)
