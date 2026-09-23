"""Fresh reviewer oracle (different code path from lc_oracle.py).
Enumeration: sympy low_index_subgroups of the Wirtinger/Artin presentation <a,b|aba=bab>
(all transitive actions up to conjugacy, index <= N), INCLUDING a=0 (meridian an n-cycle).
Optional random mode: random genus-0/any dessins (X involution, Y order 3) lifted with c=1.
H_1 of the branched cover: lifted Wirtinger 2-complex + one 2-cell per meridian cycle,
own integer elimination (no sympy SNF).  Checks: RH formula with ACTUAL fixed counts,
|H_1| = n' 2^eps2 3^eps3/6 (g'=0) / infinite (g'>0), and H_1=0 & <=2 cones <=> e=2a."""
import sys, random
from math import gcd
def cyc(p):
    s, out = set(), []
    for i in range(len(p)):
        if i in s: continue
        c = []; j = i
        while j not in s: s.add(j); c.append(j); j = p[j]
        out.append(c)
    return out
def comp(p, q): return [q[p[i]] for i in range(len(p))]   # p then q
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return r
def h1_order(A, B, n):
    """cells: edges (g,i); relator a b a b^-1 a^-1 b^-1 at each sheet; meridian a^k per a-cycle"""
    P = {'a': A, 'b': B}; Pi = {'a': inv(A), 'b': inv(B)}
    col = {(g, i): 2*i + (g == 'b') for i in range(n) for g in 'ab'}
    rows = []
    def walk(v, word):
        r = [0]*(2*n)
        for g, s in word:
            if s > 0: r[col[(g, v)]] += 1; v = P[g][v]
            else: v = Pi[g][v]; r[col[(g, v)]] -= 1
        assert v == v0[0]
        return r
    v0 = [0]
    for i in range(n):
        v0[0] = i; rows.append(walk(i, [('a',1),('b',1),('a',1),('b',-1),('a',-1),('b',-1)]))
    for c in cyc(A):
        v0[0] = c[0]; rows.append(walk(c[0], [('a', 1)]*len(c)))
    # boundary d1: edge (g,i) -> v_{P[g][i]} - v_i ; H_1 = ker d1 / im d2. Use Z^E / im d2 has
    # torsion = torsion of H_1 and free rank = rank H_1 + (n-1).  So compute Z^E/im d2.
    M = [r[:] for r in rows]; m = len(M); k = 2*n; diag = []
    # integer diagonalisation
    M = [row for row in M if any(row)]
    while M:
        # pick smallest nonzero entry
        best = None
        for i, row in enumerate(M):
            for j, x in enumerate(row):
                if x and (best is None or abs(x) < abs(M[best[0]][best[1]])): best = (i, j)
        if best is None: break
        i, j = best; p = M[i][j]; done = True
        for r in range(len(M)):
            if r != i and M[r][j]:
                q = M[r][j] // p; M[r] = [x - q*y for x, y in zip(M[r], M[i])]
                if M[r][j]: done = False
        for cc in range(k):
            if cc != j and M[i][cc]:
                q = M[i][cc] // p
                for r in range(len(M)): M[r][cc] -= q*M[r][j]
                if M[i][cc]: done = False
        if done:
            diag.append(abs(p)); M.pop(i)
            M = [row for row in M if any(row)]
    free = k - len(diag) - (n - 1)
    tors = 1
    for d in diag: tors *= d
    # divisibility fix-up not needed for the ORDER (product of diagonal = product of invariants)
    return None if free > 0 else tors
def analyse(A, B, n):
    X = comp(comp(A, B), A); Y = comp(A, B)           # x=s1 s2 s1, y=s1 s2 (right action)
    assert comp(X, X) == comp(comp(Y, Y), Y) and comp(inv(Y), X) == A
    H = comp(X, X); c = len(cyc(H)[0]); assert all(len(z) == c for z in cyc(H))
    cl = sorted(len(z) for z in cyc(A)); e = cl[-1]; a = sum(1 for z in cl if z == 1)
    if not (cl.count(e) == 1 and all(z == 1 for z in cl[:-1])) and e > 1: return None
    if e == 1: return None
    blk = {}
    for z in cyc(H):
        for i in z: blk[i] = min(z)
    Bs = sorted(set(blk.values())); nb = len(Bs)
    ind = lambda P: {blk[i]: blk[P[i]] for i in range(n)}
    Xb, Yb, Ab = ind(X), ind(Y), ind(A)
    def ncyc(Q):
        s, k = set(), 0
        for b in Bs:
            if b in s: continue
            k += 1; j = b
            while j not in s: s.add(j); j = Q[j]
        return k
    g2 = nb + 2 - ncyc(Xb) - ncyc(Yb) - ncyc(Ab); assert g2 % 2 == 0; g = g2 // 2
    e2 = sum(Xb[b] == b for b in Bs); e3 = sum(Yb[b] == b for b in Bs)
    ok1 = e % c == 0 and a % c == 0 and 5*a == e + c*(6 - 3*e2 - 4*e3 - 12*g)
    hh = h1_order(A, B, n)
    ok2 = (g > 0 and hh is None) or (g == 0 and hh is not None and 6*hh == nb * 2**e2 * 3**e3)
    cones = e2 + e3 + (c > 1)
    s3like = (hh == 1 and g == 0 and cones <= 2)
    ok3 = s3like == (e == 2*a)
    return (n, e, a, c, g, e2, e3, hh, ok1, ok2, ok3)
if __name__ == '__main__':
    mode = sys.argv[1]
    res = set()
    if mode == 'lowindex':
        from sympy.combinatorics.free_groups import free_group
        from sympy.combinatorics.fp_groups import FpGroup, low_index_subgroups
        F, ga, gb = free_group('a b'); G = FpGroup(F, [ga*gb*ga*gb**-1*ga**-1*gb**-1])
        for C in low_index_subgroups(G, int(sys.argv[2])):
            T = C.table; n = len(T)
            A = [T[i][0] for i in range(n)]; B = [T[i][2] for i in range(n)]
            r = analyse(A, B, n)
            if r: res.add(r)
    for r in sorted(res, key=str): print(r, '' if all(r[8:]) else 'FAIL')
    print('rows', len(res), 'FAILS', sum(1 for r in res if not all(r[8:])))
def transitive(gens, n):
    s, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gens:
            if g[i] not in s: s.add(g[i]); st.append(g[i])
    return len(s) == n
def rand_dessin(n, f2, f3, rng):
    """X involution with f2 fixed points, Y order 3 with f3 fixed points (c=1 lifts)."""
    p = list(range(n)); rng.shuffle(p); X = list(range(n))
    for k in range(f2, n, 2): X[p[k]], X[p[k+1]] = p[k+1], p[k]
    p = list(range(n)); rng.shuffle(p); Y = list(range(n))
    for k in range(f3, n, 3): Y[p[k]], Y[p[k+1]], Y[p[k+2]] = p[k+1], p[k+2], p[k]
    return X, Y
if __name__ == '__main__' and sys.argv[1] == 'random':
    rng = random.Random(int(sys.argv[3])); want = eval(sys.argv[2])   # list of (n,f2,f3)
    res = {}
    import time; t0 = time.time()
    while time.time() - t0 < float(sys.argv[4]):
        n, f2, f3 = rng.choice(want)
        X, Y = rand_dessin(n, f2, f3, rng)
        A = comp(inv(Y), X); B = comp(inv(A), Y)
        if not transitive([A, B], n): continue
        r = analyse(A, B, n)
        if r and (r[:3] not in res): res[r[:3]] = r
    for k in sorted(res): print(res[k], '' if all(res[k][8:]) else 'FAIL')
    print('types', len(res), 'FAILS', sum(1 for r in res.values() if not all(r[8:])))
