"""Reviewer oracle (independent code path).
Enumerate pairs (x,y) in S_n with x^2 = y^Q central-free check, transitive, m = y^-k x
(T(2,Q), Q=2k+1). H_1 of the Fox completion by Reidemeister-Schreier on the 2-bridge
complex <a,b | (ab)^k a (b(ab)^k)^-1>, a=m, b=a^-1 y, plus one 2-cell per a-cycle;
own integer Smith reduction. Compare with LC and (Eu) computed from own Seifert data."""
import sys
from itertools import permutations
from math import gcd
from fractions import Fraction as F

def mul(p, q):  # right action: i -> q[p[i]]  (p first)
    return tuple(q[i] for i in p)
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def power(p, k):
    r = tuple(range(len(p)))
    if k < 0: p, k = inv(p), -k
    for _ in range(k): r = mul(r, p)
    return r
def cyc(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c = []; j = i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(c)
    return out
def trans(gs, n):
    s = {0}; st = [0]
    while st:
        i = st.pop()
        for g in gs:
            if g[i] not in s: s.add(g[i]); st.append(g[i])
    return len(s) == n

def snf_torsion(rows, ncols):
    """return (free rank, torsion list) of Z^ncols / rowspan"""
    M = [r[:] for r in rows if any(r)]
    rank = 0; diag = []
    col = 0
    A = M
    r0 = 0
    # full Smith via repeated pivoting
    while True:
        A = [r for r in A if any(r)]
        if not A: break
        # pick smallest nonzero entry
        best = None
        for i, r in enumerate(A):
            for j, v in enumerate(r):
                if v and (best is None or abs(v) < best[0]): best = (abs(v), i, j)
        _, i, j = best
        piv = A[i][j]
        done = True
        for t in range(len(A)):
            if t != i and A[t][j]:
                q = A[t][j] // piv
                A[t] = [x - q*y for x, y in zip(A[t], A[i])]
                if A[t][j]: done = False
        for c in range(ncols):
            if c != j and A[i][c]:
                q = A[i][c] // piv
                for t in range(len(A)): A[t][c] -= q*A[t][j]
                if A[i][c]: done = False
        if done:
            diag.append(abs(piv))
            A.pop(i)
            for t in range(len(A)): A[t][j] = 0
    # diag entries may not satisfy divisibility, but the group is prod Z/d
    free = ncols - len(diag)
    tors = sorted(d for d in diag if d > 1)
    return free, tors

def h1_fox(a, b, k, n):
    gens = {'a': a, 'b': b}
    E = {}
    for g in 'ab':
        for i in range(n): E[(g, i)] = len(E)
    rows = []
    def trace(word, i):
        v = [0]*len(E)
        for g, s in word:
            p = gens[g]
            if s == 1: v[E[(g, i)]] += 1; i = p[i]
            else: i = inv(p)[i]; v[E[(g, i)]] -= 1
        return v, i
    ab = [('a', 1), ('b', 1)]
    lhs = ab*k + [('a', 1)]
    rhs = [('b', 1)] + ab*k
    rel = lhs + [(g, -s) for g, s in reversed(rhs)]
    for i in range(n):
        v, j = trace(rel, i); assert j == i; rows.append(v)
    for c in cyc(a):
        v, j = trace([('a', 1)]*len(c), c[0]); assert j == c[0]; rows.append(v)
    # spanning tree edges set to zero
    seen = {0}; st = [0]
    while st:
        i = st.pop()
        for g in 'ab':
            j = gens[g][i]
            if j not in seen:
                seen.add(j); st.append(j); v = [0]*len(E); v[E[(g, i)]] = 1; rows.append(v)
    return snf_torsion(rows, len(E))

def seifert(x, y, m, P, Q, n):
    h = power(x, P)
    hl = {len(c) for c in cyc(h)}; assert len(hl) == 1
    c = hl.pop(); N = n // c
    orb = {}
    for t, cc in enumerate(cyc(h)):
        for i in cc: orb[i] = t
    def base_cycles(g):
        gb = [None]*N
        for i in range(n): gb[orb[i]] = orb[g[i]]
        return cyc(tuple(gb))
    cones = []; zP = zQ = 0
    for cc in base_cycles(x):
        zP += 1
        if len(cc) < P: cones.append(P // len(cc))
    for cc in base_cycles(y):
        zQ += 1
        if len(cc) < Q: cones.append(Q // len(cc))
    mt = sorted((len(cc) for cc in cyc(m)), reverse=True)
    e = mt[0]; a = n - e
    b = 1 + a // c
    twog = 2 - (zP + zQ + b - N)
    allc = cones + ([c] if c > 1 else [])
    return dict(c=c, N=N, e=e, a=a, twog=twog, cones=allc, short=cones)

def run(Q, nmax):
    P, k = 2, (Q-1)//2
    stats = dict(reps=0, g0=0, lc_ok=0, lc_bad=0, eu_ok=0, eu_bad=0, b1bad=0, s3=set(), lens31=[])
    for n in range(2, nmax+1):
        perms = list(permutations(range(n)))
        for y in perms:
            yq = power(y, Q)
            for x in perms:
                if power(x, P) != yq: continue
                if not trans([x, y], n): continue
                m = mul(power(y, -k), x)
                mt = sorted((len(cc) for cc in cyc(m)), reverse=True)
                if len(mt) > 1 and mt[1] > 1: continue
                if mt[0] < 2: continue
                stats['reps'] += 1
                a_, b_ = m, mul(inv(m), y)
                free, tors = h1_fox(a_, b_, k, n)
                S = seifert(x, y, m, P, Q, n)
                if free != S['twog']: stats['b1bad'] += 1
                if S['twog'] != 0: continue
                stats['g0'] += 1
                D = sum(1 - F(1, al) for al in S['short'])
                e, a, c = S['e'], S['a'], S['c']
                if a*(P+Q) == e*(P*Q-P-Q) + c*P*Q*(1-D): stats['lc_ok'] += 1
                else: stats['lc_bad'] += 1
                pr = 1
                for al in S['cones']: pr *= al
                order = 1
                for t in tors: order *= t
                if F(S['N']*pr, c*P*Q) == order: stats['eu_ok'] += 1
                else: stats['eu_bad'] += 1
                if order == 1 and len(S['cones']) <= 2: stats['s3'].add((e, a, c, tuple(S['cones'])))
                if (Q, e, a) == (3, 3, 1): stats['lens31'].append((tors, S['cones']))
    return stats

if __name__ == '__main__':
    for Q, nmax in [(3, 6), (5, 6)]:
        s = run(Q, nmax); l31 = s.pop('lens31')
        print(f"T(2,{Q}) n<={nmax}", s)
        if Q == 3: print("  (e,a)=(3,1) reps:", len(l31), "H1 torsion set:", sorted({tuple(t) for t, _ in l31}))
