"""w11r3 local orbit at a unibranch (P,Q) point: two independent paths.
Path A (Seifert/orbifold): from a permutation rep of <x,y | x^P=y^Q> compute
  c = order of central h=x^P, base cover on N=n/c h-orbits, cycle counts z_P,z_Q,
  filled boundary circles, underlying genus g, cone orders (P/l, Q/l', and
  alpha=len*c/|orbit| on each filled torus), then the closed form
  a(P+Q) = e(PQ-P-Q) + cPQ(1-Delta)   (valid when g=0, m of type (e,1^a)).
Path B (no Seifert input): cellular H_1 of the Fox completion, built from the
  cover of the presentation 2-complex of <x,y|x^P y^-Q> plus one 2-cell per
  meridian cycle.  Oracle: b_1 in {2g,2g+1}; H_1=0 forces g=0.
Brute force: 2-bridge presentation of T(2,2k+1): meridians a (fixed type), b a
conjugate, relation (ab)^k a = b (ab)^k, y=ab, x=(ab)^k a, m=a."""
import sys
from itertools import permutations
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def comp(p, q):            # apply p first, then q
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pw(p, k):
    r = tuple(range(len(p)))
    for _ in range(k): r = comp(r, p)
    return r
def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(c)
    return out
def transitive(gens, n):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gens:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == n

def path_A(X, Y, M, P, Q):
    n = len(X); h = pw(X, P)
    assert h == pw(Y, Q) and comp(h, X) == comp(X, h) and comp(h, Y) == comp(Y, h)
    hc = cycles(h); c = len(hc[0]); assert all(len(z) == c for z in hc)
    orb = {i: k for k, z in enumerate(hc) for i in z}; N = len(hc)
    def on_orbits(p):
        q = [None] * N
        for i in range(n): q[orb[i]] = orb[p[i]]
        return tuple(q)
    cx, cy, cm = cycles(on_orbits(X)), cycles(on_orbits(Y)), cycles(on_orbits(M))
    chi = len(cx) + len(cy) + len(cm) - N           # underlying RH, all tori filled
    g2 = 2 - chi                                     # = 2g
    cones = [P // len(z) for z in cx if len(z) < P] + [Q // len(z) for z in cy if len(z) < Q]
    # filled tori: <m,h>-orbits on sheets; alpha = mlen*c/|orbit|
    seen = set()
    for z in cycles(M):
        if z[0] in seen: continue
        o = set(); st = [z[0]]
        while st:
            i = st.pop()
            if i in o: continue
            o.add(i); st += [M[i], h[i]]
        seen |= o; al = len(z) * c // len(o)
        assert len(z) * c % len(o) == 0
        if al > 1: cones.append(al)
    return dict(c=c, N=N, g2=g2, cones=sorted(cones))

def snf_invariants(rows, ncols):
    if not rows: return 0, []
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    return len(d), [v for v in d if v > 1]

def path_B(X, Y, M_word, P, Q):
    """H_1 of Fox completion. Edges: x_i (i->X[i]) index i, y_i index n+i."""
    n = len(X); Xi, Yi = inv(X), inv(Y); E = 2 * n
    def trace(word, s):          # word: list of (gen, +-1); returns chain, end
        v = [0] * E
        for g, e in word:
            G, Gi, off = (X, Xi, 0) if g == 'x' else (Y, Yi, n)
            if e > 0: v[off + s] += 1; s = G[s]
            else: s = Gi[s]; v[off + s] -= 1
        return v, s
    rel = [('x', 1)] * P + [('y', -1)] * Q
    rows = []
    for s in range(n):
        v, t = trace(rel, s); assert t == s; rows.append(v)
    # meridian permutation and its cycles
    Mp = tuple(trace(M_word, s)[1] for s in range(n))
    for z in cycles(Mp):
        v = [0] * E; s = z[0]
        for _ in range(len(z)):
            w, s = trace(M_word, s); v = [a + b for a, b in zip(v, w)]
        assert s == z[0]; rows.append(v)
    d1 = [[0] * n for _ in range(E)]                 # boundary matrix d1 (E x n)
    for i in range(n): d1[i][X[i]] += 1; d1[i][i] -= 1; d1[n + i][Y[i]] += 1; d1[n + i][i] -= 1
    r1, _ = snf_invariants(d1, n)
    r2, tors = snf_invariants(rows, E)
    return E - r1 - r2, tors, Mp

def closed_form(P, Q, e, a, c, cones):
    """Delta from the short x/y cycles (cones other than the M_j cone c)."""
    rest = list(cones)
    if c > 1: rest.remove(c)
    # a cone alpha over P (resp. Q) came from a cycle of length P/alpha: 1-l/P = 1-1/alpha
    D = sum(1 - 1 / al for al in rest)
    return abs(a * (P + Q) - (e * (P * Q - P - Q) + c * P * Q * (1 - D))) < 1e-9

def brute(k, nmax):
    P, Q = 2, 2 * k + 1
    stats = dict(reps=0, g0=0, cf_ok=0, orc_bad=0, h1zero=0, h1zero_g0=0, s3cand=0,
                 euler_ok=0, euler_bad=0, s3_types=set())
    for n in range(2, nmax + 1):
        for e in range(2, n + 1):
            a_ = n - e
            A = tuple(list(range(1, e)) + [0] + list(range(e, n)))   # (0..e-1) cycle
            seenB = set()
            for g in permutations(range(n)):
                B = comp(comp(inv(g), A), g)
                if B in seenB: continue
                seenB.add(B)
                ab = comp(A, B); y = ab; x = comp(pw(ab, k), A)
                # relation (ab)^k a = b (ab)^k
                if comp(pw(ab, k), A) != comp(B, pw(ab, k)): continue
                if not transitive([A, B], n): continue
                stats['reps'] += 1
                ra = path_A(x, y, A, P, Q)
                # meridian a = y^-k x as a word
                b1, tors, Mp = path_B(x, y, [('y', -1)] * k + [('x', 1)], P, Q)
                assert Mp == A
                if not (ra['g2'] <= b1 <= ra['g2'] + 1): stats['orc_bad'] += 1
                if ra['g2'] == 0:
                    stats['g0'] += 1
                    if closed_form(P, Q, e, a_, ra['c'], ra['cones']): stats['cf_ok'] += 1
                    # Euler lemma: |H_1| = N * prod(cones) / (c P Q)  (path B oracle)
                    pr = 1
                    for al in ra['cones']: pr *= al
                    order = 1
                    for t in tors: order *= t
                    ok = b1 == 0 and order * ra['c'] * P * Q == ra['N'] * pr
                    stats['euler_ok' if ok else 'euler_bad'] += 1
                if b1 == 0 and not tors:
                    stats['h1zero'] += 1; stats['h1zero_g0'] += ra['g2'] == 0
                    if len(ra['cones']) <= 2:
                        stats['s3cand'] += 1; stats['s3_types'].add((e, a_, ra['c'], tuple(ra['cones'])))
    return stats

if __name__ == '__main__':
    for k, nmax in ((1, 7), (2, 7)):
        print('T(2,%d) n<=%d' % (2 * k + 1, nmax), brute(k, nmax))
