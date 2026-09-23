"""w11r3 LC oracle (independent of Seifert theory): exhaustive transitive B_3-actions
on n points with sigma1 of cycle type (e,1^a), n<=NMAX.  For each: centre order c,
block-level RH data (g',eps2',eps3'), and H_1 of the Fox-completed branched cover of S^3
along the trefoil, computed CELLULARLY from the presentation complex <x,y|x^2 y^-3>
plus one 2-cell per lifted meridian (Smith normal form).  Checks:
 (P1) c | gcd(e,a) and 5a = e + c(6-3eps2'-4eps3'-12g')           [group theory]
 (P2) g'=0  => |H_1| = n' 2^eps2' 3^eps3' / 6 ; g'>0 => H_1 infinite [Seifert/Euler]
 (P3) H_1 = 0 occurs iff e = 2a                                      [smooth LC]"""
import sys
from itertools import permutations
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
def mul(p, q): return tuple(q[p[i]] for i in range(len(p)))   # apply p then q (right action)
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(c)
    return out
def order(p):
    from math import lcm; o = 1
    for c in cycles(p): o = lcm(o, len(c))
    return o
def transitive(gens, n):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gens:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == n
def word_edges(start, word, X, Y):
    """walk word (list of ('x'|'y', +-1)) from sheet start; return edge coefficient dict"""
    v, coef = start, {}
    for g, s in word:
        P = X if g == 'x' else Y
        if s == 1: k = (g, v); v = P[v]; coef[k] = coef.get(k, 0) + 1
        else: v = inv(P)[v]; k = (g, v); coef[k] = coef.get(k, 0) - 1
    assert v == start
    return coef
def h1(X, Y, S1, n):
    edges = [(g, i) for g in 'xy' for i in range(n)]
    # spanning tree by BFS on sheets
    tree, seen, st = set(), {0}, [0]
    while st:
        i = st.pop()
        for g, P in (('x', X), ('y', Y)):
            for (a, b, e) in ((i, P[i], (g, i)), (i, inv(P)[i], (g, inv(P)[i]))):
                if b not in seen: seen.add(b); tree.add(e); st.append(b)
    free = [e for e in edges if e not in tree]; idx = {e: k for k, e in enumerate(free)}
    rels = [word_edges(i, [('x', 1), ('x', 1), ('y', -1), ('y', -1), ('y', -1)], X, Y) for i in range(n)]
    for cyc in cycles(S1):                    # lifted meridian m^k, m = y^-1 x
        rels.append(word_edges(cyc[0], [('y', -1), ('x', 1)] * len(cyc), X, Y))
    M = [[0]*len(free) for _ in rels]
    for r, cf in enumerate(rels):
        for e, v in cf.items():
            if e in idx: M[r][idx[e]] += v
    snf = smith_normal_form(Matrix(M), domain=ZZ)
    d = [abs(snf[i, i]) for i in range(min(snf.shape))]
    rank = sum(1 for x in d if x != 0)
    if rank < len(free): return None           # infinite
    o = 1
    for x in d:
        if x: o *= x
    return o
fails, summary = 0, {}
for n in range(2, NMAX + 1):
    for e in range(2, n):
        a = n - e
        s1 = tuple(list(range(1, e)) + [0] + list(range(e, n)))   # (0..e-1) e-cycle
        seen_pairs = 0
        for s2 in set(permutations(range(n))):
            if sorted(len(c) for c in cycles(s2)) != sorted(len(c) for c in cycles(s1)): continue
            if mul(mul(s1, s2), s1) != mul(mul(s2, s1), s2): continue
            if not transitive([s1, s2], n): continue
            X = mul(mul(s1, s2), s1); Y = mul(s1, s2)
            assert mul(X, X) == mul(mul(Y, Y), Y) and mul(inv(Y), X) == s1
            H = mul(X, X); c = order(H)
            # block action on h-orbits
            blocks = {}; 
            for cyc in cycles(H):
                for i in cyc: blocks[i] = min(cyc)
            B = sorted(set(blocks.values())); nb = len(B)
            def ind(P): return {blocks[i]: blocks[P[i]] for i in range(n)}
            Xb, Yb, Sb = ind(X), ind(Y), ind(s1)
            z = lambda Q: len({frozenset(_orb(Q, b)) for b in B})
            def _orb(Q, b):
                o, j = {b}, Q[b]
                while j != b: o.add(j); j = Q[j]
                return o
            globals()['_orb'] = _orb
            zx, zy, zs = z(Xb), z(Yb), z(Sb)
            g2 = nb + 2 - zx - zy - zs; assert g2 % 2 == 0; g = g2 // 2
            e2 = sum(1 for b in B if Xb[b] == b); e3 = sum(1 for b in B if Yb[b] == b)
            ok1 = (e % c == 0 and a % c == 0 and 5*a == e + c*(6 - 3*e2 - 4*e3 - 12*g))
            hh = h1(X, Y, s1, n)
            pred = (nb * 2**e2 * 3**e3) if g == 0 else None
            ok2 = (hh is None and g > 0) or (g == 0 and hh is not None and 6*hh == pred)
            if not (ok1 and ok2): fails += 1; print('FAIL', n, e, a, c, g, e2, e3, hh)
            key = (n, e, a); summary.setdefault(key, set()).add((c, g, e2, e3, hh))
for k in sorted(summary):
    sm = sorted(summary[k], key=str); has0 = any(t[4] == 1 for t in sm)
    if has0 != (k[1] == 2*k[2]): fails += 1; print('P3 FAIL', k)
    print(k, 'e=2a' if k[1] == 2*k[2] else '', sm)
print('NMAX', NMAX, 'types realized', len(summary), 'FAILS', fails)
