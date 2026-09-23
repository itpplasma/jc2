# Independent check (new code path): torus-knot presentation <x,y | x^2 = y^n>
# (NOT the <a,b> Wirtinger-type presentation used by link_h1*.g, link_h1_rs.py and
# the reviewer's cover_chain_oracle.py), meridian mu = y^-k x (n = 2k+1),
# covering-complex boundary via lifted words, Smith form by PARI/GP matsnf.
# Also prints the Seifert prediction |H_1| = (n/3)*n*|e|, |e| = 4/(2n), from the
# cycle types of rho(x), rho(y), rho(mu) (Riemann-Hurwitz + pullback, proof.md s.2).
import itertools, subprocess, sys
N = int(__import__('os').environ.get('NSHEET','4'))
MUT = [int(t) for t in __import__('os').environ.get('MUTYPE','1,3').split(',')]
P = list(itertools.permutations(range(N)))
def mul(p, q):  # right action: i.(pq) = (i.p).q
    return tuple(q[p[i]] for i in range(N))
def inv(p):
    r = [0]*N
    for i in range(N): r[p[i]] = i
    return tuple(r)
E = tuple(range(N))
def pw(p, m):
    r = E; b = p if m >= 0 else inv(p)
    for _ in range(abs(m)): r = mul(r, b)
    return r
def cyc(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen: continue
        L, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; L += 1
        out.append(L)
    return sorted(out)
def transitive(gens):
    orb, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gens:
            for j in (g[i], inv(g)[i]):
                if j not in orb: orb.add(j); st.append(j)
    return len(orb) == N
def lift(word, s, rho, col):  # word: list of (gen, +-1); returns chain (dict) and end sheet
    ch = {}; c = s
    for g, e in word:
        if e > 0:
            ch[(g, c)] = ch.get((g, c), 0) + 1; c = rho[g][c]
        else:
            c = inv(rho[g])[c]; ch[(g, c)] = ch.get((g, c), 0) - 1
    return ch, c
def h1(n):
    k = (n-1)//2
    rel = [('x',1)]*2 + [('y',-1)]*n
    mu = [('y',-1)]*k + [('x',1)]
    res = []
    for X in P:
        for Y in P:
            if pw(X, 2) != pw(Y, n): continue
            M = mul(pw(Y, -k), X)
            if cyc(M) != MUT: continue
            if not transitive([X, Y]): continue
            rho = {'x': X, 'y': Y}
            cols = []
            for s in range(N):
                ch, c = lift(rel, s, rho, None); assert c == s
                cols.append(ch)
            # <mu>-orbits: one lifted loop mu^e per orbit
            seen = set()
            for s in range(N):
                if s in seen: continue
                ch, c, e = {}, s, 0
                while True:
                    part, c = lift(mu, c, rho, None); e += 1
                    for kk, v in part.items(): ch[kk] = ch.get(kk, 0) + v
                    seen.add(c)
                    if c == s: break
                cols.append(ch)
            idx = {(g, s): i for i, (g, s) in enumerate((g, s) for g in 'xy' for s in range(N))}
            hh = pw(Y, n)
            rows = [[0]*len(cols) for _ in idx]
            for j, ch in enumerate(cols):
                for kk, v in ch.items(): rows[idx[kk]][j] += v
            # Seifert prediction from cycle types
            cy, cx = cyc(Y), cyc(X)
            alphas = [n//__import__('math').gcd(n, r) for r in cy] + [2//__import__('math').gcd(2, r) for r in cx]
            prod = 1
            for a in alphas: prod *= a
            pred = (prod * N, 2*n) if (prod*N) % (2*n) else prod * N // (2*n)  # |H_1| = prod(alpha)*|e|, |e| = N/(2n) when rho(h)=1
            res.append((rows, pred if hh == E else 'rho(h)!=1', tuple(cx), tuple(cy)))
    return res
def gp_snf(mats):
    prog = ";".join("print(matsnf(Mat([%s])))" % ";".join(",".join(map(str, r)) for r in m) for m in mats)
    out = subprocess.run(["gp", "-q", "-f"], input=prog + "\n", capture_output=True, text=True, timeout=110).stdout
    return out.strip().splitlines()
ns = [int(a) for a in sys.argv[1:]] or list(range(3, 40, 2))
for n in ns:
    res = h1(n)
    if not res: print("n=%d reps=0" % n); continue
    outs = gp_snf([r[0] for r in res])
    summ = set()
    for (rows, pred, cx, cy), o in zip(res, outs):
        d = [int(t) for t in o.strip('[]').replace(' ', '').split(',') if t != '']
        # coker(Z^{cols} -> Z^8) = H_1 (+) Z^3: nonzero diag entries are the invariant
        # factors of im; zeros/missing rows are free
        free = 2*N - sum(1 for t in d if t != 0)
        tors = tuple(sorted(t for t in d if t > 1))
        summ.add((tors, free - (N-1), pred, cx, cy))
    print("n=%d reps=%d result(torsion,b1,SeifertPred,ctype x,ctype y)=%s expect Z/%s" % (n, len(res), sorted(summ), (2*n//3 if n % 3 == 0 else '-')))
