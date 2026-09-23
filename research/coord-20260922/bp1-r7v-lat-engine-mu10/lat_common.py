# Shared permutation/H1 utilities. mul/order/cusp_residues copied verbatim in
# convention from bm3-r7v-sole-active-r3-mu8-4cycle/pairs_py.py (same engine,
# generalized to variable N and U). h1() copied verbatim from that packet's
# links_py.py (same engine, generalized n, U already a parameter there).
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def parse_rep(s):
    return [tuple(int(x) for x in part.split(',')) for part in s.strip().split('|')]

def mul(p, q):  # apply p first, then q  (x -> q[p[x]])  [pairs_py.py convention]
    n = len(p)
    return tuple(q[p[x]] for x in range(n))

def order(p):
    n = len(p); ID = tuple(range(n))
    q, k = p, 1
    while q != ID: q, k = mul(q, p), k + 1
    return k

def supp(p):
    return {i for i in range(len(p)) if p[i] != i}

def cusp_residues(a, b):
    # [pairs_py.py cusp_residues, verbatim convention] returns (o, list-of-n)
    n = len(a); ID = tuple(range(n))
    c = mul(a, b); o = order(c); res = []
    ck = ID
    for k in range(o):
        if mul(ck, a) == mul(b, ck): res.append(2 * k + 1)
        ck = mul(ck, c)
    return o, res

def restrict(p, S):
    idx = {x: i for i, x in enumerate(S)}
    return tuple(idx[p[x]] for x in S)

def word(n):
    w1 = [('a' if i % 2 == 0 else 'b') for i in range(n)]
    w2 = [('b' if i % 2 == 0 else 'a') for i in range(n)]
    return [(x, 1) for x in w1] + [(x, -1) for x in reversed(w2)]

def h1(pa, pb, n):
    # [links_py.py h1(), verbatim]
    U = len(pa); P = {'a': pa, 'b': pb}
    inv = {x: tuple(sorted(range(U), key=lambda j: P[x][j])) for x in P}
    col = lambda x, i: (0 if x == 'a' else U) + i
    cols = []
    R = word(n)
    for i in range(U):
        v = [0] * (2 * U); cur = i
        for x, e in R:
            if e == 1: v[col(x, cur)] += 1; cur = P[x][cur]
            else: cur = inv[x][cur]; v[col(x, cur)] -= 1
        assert cur == i
        cols.append(v)
    seen = set()
    for i in range(U):
        if i in seen: continue
        v = [0] * (2 * U); cur = i
        while True:
            seen.add(cur); v[col('a', cur)] += 1; cur = pa[cur]
            if cur == i: break
        cols.append(v)
    M = Matrix(cols).T
    S = smith_normal_form(M, domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape))]
    rank = sum(1 for d in diag if d != 0)
    free = 2 * U - rank - (U - 1)
    tors = [d for d in diag if d > 1]
    return free, tors
