#!/usr/bin/env python3
"""Path B (independent of GAP): brute-force transitive permutation representations of the
2-bridge torus-knot group T(2,q) = <a,b | (ab)^k a = b (ab)^k>, q = 2k+1 (a, b meridians),
of degree d with a -> (e-cycle, 1^(d-e)), and H_1 of the branched cover by Fox calculus
plus sympy invariant factors.  Usage: pathB_bridge.py q e d [d2 ...]
Output: number of solutions b (not up to conjugacy), transitive ones, collected H_1."""
import sys, itertools, collections
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import invariant_factors


def cycles_type_candidates(d, e):
    """all permutations of [0,d) with cycle type (e, 1^(d-e)) as int8 array (N,d)."""
    out = []
    ident = np.arange(d, dtype=np.int16)
    for supp in itertools.combinations(range(d), e):
        s0, rest = supp[0], supp[1:]
        for order in itertools.permutations(rest):
            cyc = (s0,) + order
            p = ident.copy()
            for i in range(e):
                p[cyc[i]] = cyc[(i + 1) % e]
            out.append(p)
    return np.array(out, dtype=np.int16)


def apply_word(word, a, B):
    """right action: s -> s.w ; word letters 'a','b' (positive only)."""
    N, d = B.shape
    cur = np.tile(np.arange(d, dtype=np.int16), (N, 1))
    for L in word:
        cur = a[cur] if L == 'a' else np.take_along_axis(B, cur, axis=1)
    return cur


def transitive(a, b, d):
    seen, stack = {0}, [0]
    while stack:
        s = stack.pop()
        for t in (a[s], b[s]):
            if t not in seen:
                seen.add(int(t)); stack.append(int(t))
    return len(seen) == d


def fox_h1(rel, perms, d):
    """rel: list of (gen, +-1); perms: dict gen->array. Returns H_1 of branched cover."""
    gens = sorted(perms)
    col = {(g, s): i * d + s for i, g in enumerate(gens) for s in range(d)}
    inv = {g: np.argsort(perms[g]) for g in gens}
    rows = []
    for s0 in range(d):
        row = [0] * (len(gens) * d); s = s0
        for g, ex in rel:
            if ex > 0:
                row[col[(g, s)]] += 1; s = int(perms[g][s])
            else:
                s = int(inv[g][s]); row[col[(g, s)]] -= 1
        assert s == s0
        rows.append(row)
    m = perms[gens[0]]; seen = set()
    for s0 in range(d):
        if s0 in seen:
            continue
        row = [0] * (len(gens) * d); s = s0
        while True:
            row[col[(gens[0], s)]] += 1; seen.add(s); s = int(m[s])
            if s == s0:
                break
        rows.append(row)
    M = Matrix(rows)
    inf = [abs(int(x)) for x in invariant_factors(M, domain=ZZ)]
    rank = sum(1 for x in inf if x != 0)
    free = len(gens) * d - rank - (d - 1)
    return tuple([0] * free + sorted(x for x in inf if x > 1))


def main():
    q, e = int(sys.argv[1]), int(sys.argv[2])
    k = (q - 1) // 2
    lhs = 'ab' * k + 'a'; rhs = 'b' + 'ab' * k
    rel = [(c, 1) for c in lhs] + [(c, -1) for c in reversed(rhs)]
    for d in map(int, sys.argv[3:]):
        a = np.arange(d, dtype=np.int16); a[:e] = np.roll(np.arange(e), -1)
        B = cycles_type_candidates(d, e)
        ok = np.all(apply_word(lhs, a, B) == apply_word(rhs, a, B), axis=1)
        sols = B[ok]
        tr = [b for b in sols if transitive(a, b, d)]
        h = collections.Counter(fox_h1(rel, {'a': a, 'b': b}, d) for b in tr)
        print(f"T(2,{q}) e={e} d={d}: candidates={len(B)} relation-sols={len(sols)} "
              f"transitive={len(tr)} H1={dict(h)}", flush=True)


if __name__ == '__main__':
    main()
