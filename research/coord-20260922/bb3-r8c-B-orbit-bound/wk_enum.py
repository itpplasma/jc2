# bb3 row 8c: single-piece complementary regions W_k beyond an outer torus of Q~.
# Group (counter-model B coordinates, bb1-r8c-graph-manifold-covers s.1, GAP-checked there):
#   pi1(P_1) = <x=l_x, y=l_y, t | [x,y], t^3 = x^3 y^2>,  m_1 = a = t^-1 x y,  h_1 = t^3 = (3,2),  h_2 = (2,3).
# (a = t^-1 l_x l_y is derived from l_y=a2a1a0, l_x=a0^-1 a1^-1 t; re-verified in check_group() below.)
# A connected cover R~ of P_1 with ONE lift of T of index N=9d is: points Z^2/Lam, x,y translations, t a
# permutation with t^3 = translation by h_1.  Keller inner tori (orbits of <a,h_1>): retained (a = id) or
# missing f=1 (a^4 = h_1, i.e. sigma = h^-1 m^4 trivial).  W = R~ with inner fills.  We compute H_1(W) and the
# kernel lambda of Lam -> H_1(W), then q = |det(F lambda, h_2)|/d  (= |lambda . h~_2| on the torus).
import itertools, subprocess, sys, math, json
H1V, H2V = (3, 2), (2, 3)

def hnf_lattices(N):
    for A in range(1, N + 1):
        if N % A: continue
        C = N // A
        for B in range(C):
            yield (A, B, C)

class Lat:
    def __init__(s, A, B, C): s.A, s.B, s.C = A, B, C; s.N = A * C
    def red(s, u, v):
        i = u % s.A; k = (u - i) // s.A; v2 = v - k * s.B
        return (i, v2 % s.C)
    def pts(s): return [(i, j) for i in range(s.A) for j in range(s.C)]
    def member(s, u, v): return s.red(u, v) == (0, 0)
    def order(s, w):
        k = 1
        while not s.member(k * w[0], k * w[1]): k += 1
        return k
    def basis(s): return [(s.A, s.B), (0, s.C)]

def compose_word(perm, word, p):
    # right action, letters: 'x','y','t' and capitals for inverses
    for c in word: p = perm[c][p]
    return p

def check_group():
    # free semidirect model F(a0,a1,a2) x| Z with t a_k t^-1 = a_{k-1}; verify [lx,ly]=1, lx^3 ly^2 = t^3, a0 = t^-1 lx ly
    def red(w):
        out = []
        for g in w:
            if out and out[-1][0] == g[0] and out[-1][1] == -g[1]: out.pop()
            else: out.append(g)
        return out
    def mul(e1, e2):
        (w1, n1), (w2, n2) = e1, e2
        return (red(w1 + [((k - n1) % 3, s) for k, s in w2]), n1 + n2)
    def inv(e):
        w, n = e
        wi = [(k, -s) for k, s in reversed(w)]
        return ([((k + n) % 3, s) for k, s in wi], -n)
    a0 = ([(0, 1)], 0); a1 = ([(1, 1)], 0); a2 = ([(2, 1)], 0); t = ([], 1)
    ly = mul(mul(a2, a1), a0); lx = mul(mul(inv(a0), inv(a1)), t)
    assert mul(lx, ly) == mul(ly, lx)
    t3 = mul(mul(t, t), t)
    assert mul(mul(mul(lx, lx), lx), mul(ly, ly)) == t3
    assert mul(inv(t), mul(lx, ly)) == a0
    assert mul(inv(t), mul(a0, t)) == a1  # t^-1 a_k t = a_{k+1}
    return True

def set_partitions_sizes(items, sizes=(1, 2, 4)):
    # yield lists of blocks (tuples), each block size in sizes
    if not items: yield []; return
    first, rest = items[0], items[1:]
    for s in sizes:
        if s - 1 > len(rest): continue
        for comb in itertools.combinations(rest, s - 1):
            rem = [r for r in rest if r not in comb]
            for tail in set_partitions_sizes(rem, sizes):
                yield [(first,) + comb] + tail

def build_perms(L, a):
    pts = L.pts()
    X = {p: L.red(p[0] + 1, p[1]) for p in pts}; Y = {p: L.red(p[0], p[1] + 1) for p in pts}
    ainv = {v: k for k, v in a.items()}
    T = {p: ainv[L.red(p[0] + 1, p[1] + 1)] for p in pts}          # t = x y a^-1 (right action)
    inv = lambda P: {v: k for k, v in P.items()}
    return {'x': X, 'y': Y, 't': T, 'X': inv(X), 'Y': inv(Y), 'T': inv(T)}

def cover_candidates(L, o, maxc):
    """enumerate Keller a's on Z^2/L (a commutes with h, blocks R/g1/g2/g4), keep t^3=h and genus-0 counts."""
    h = H1V; pts = L.pts(); N = L.N; Db = N // o
    seen, cyc = set(), []
    for p in pts:
        if p in seen: continue
        cyc.append(p)
        for k in range(o): seen.add(L.red(p[0] + k * h[0], p[1] + k * h[1]))
    sh = lambda c, k: L.red(c[0] + k * h[0], c[1] + k * h[1])
    out = []
    for blocks in set_partitions_sizes(list(range(len(cyc)))):
        b = len(blocks)
        if (b - 1) % 2: continue
        n1 = (b - 1) // 2; n3 = Db - 3 * n1
        if n3 < 0 or n3 > maxc: continue
        if o % 2 == 0 and any(len(B) == 2 for B in blocks): continue
        ng2 = sum(len(B) == 2 for B in blocks)
        singles = [B for B in blocks if len(B) == 1]
        for lab in itertools.product(('R', 'g1') if o % 2 else ('R',), repeat=len(singles)):
            ng1 = lab.count('g1')
            if n3 + ng1 + ng2 > maxc: continue
            # choices for g2 and g4 blocks
            opts = []
            for B in blocks:
                if len(B) == 1: continue
                if len(B) == 2: opts.append([('g2', B, (s,)) for s in range(o)])
                else:
                    opts.append([('g4', (B[0],) + perm, s) for perm in itertools.permutations(B[1:])
                                 for s in itertools.product(range(o), repeat=3)])
            for choice in itertools.product(*opts):
                a = {}
                for B, l in zip(singles, lab):
                    c = cyc[B[0]]
                    u = 0 if l == 'R' else pow(4, -1, o)
                    for k in range(o): a[sh(c, k)] = sh(c, k + u)
                for kind, B, s in choice:
                    if kind == 'g2':
                        s1 = s[0]; s2 = ((o + 1) // 2 - s1) % o; sl = [s1, s2]
                    else:
                        sl = list(s) + [(1 - sum(s)) % o]
                    m = len(B)
                    for i in range(m):
                        ci, cj = cyc[B[i]], cyc[B[(i + 1) % m]]
                        for k in range(o): a[sh(ci, k)] = sh(cj, k + sl[i])
                P = build_perms(L, a)
                if any(compose_word(P, 'ttt', p) != sh(p, 1) for p in pts): continue
                # t-cycle structure: singles (length o) are cone-3 points
                tl, sn = [], set()
                for p in pts:
                    if p in sn: continue
                    q, n = p, 0
                    while True:
                        sn.add(q); q = P['t'][q]; n += 1
                        if q == p: break
                    tl.append(n)
                if sum(1 for n in tl if n == o and o % 3) != n3: continue
                cones = [3] * n3 + [4] * ng1 + [2] * ng2
                out.append((blocks, lab, choice, P, cones))
    return out

def chain_data(L, P, blocks, lab, choice, cyc_of):
    """boundary columns (relators + fills) in C_1 = Z^{3N} (edges (p,g), g in x,y,t) and the 2 lifted Lam-basis cycles."""
    pts = L.pts(); idx = {p: i for i, p in enumerate(pts)}; N = len(pts)
    gi = {'x': 0, 'y': 1, 't': 2}
    def lift(word, p):
        v = [0] * (3 * N)
        for c in word:
            if c.islower():
                v[3 * idx[p] + gi[c]] += 1; p = P[c][p]
            else:
                p = P[c][p]; v[3 * idx[p] + gi[c.lower()]] -= 1
        return v, p
    cols = []
    for p in pts:
        for w in ('xyXY', 'tttYYXXX'):
            v, q = lift(w, p); assert q == p; cols.append(v)
    a_word, s_word = 'Txy', 'TTT' + 'Txy' * 4
    for B, l in cyc_of:
        w = a_word if l == 'R' else s_word
        for p in B:
            v, q = lift(w, p); assert q == p, (l, w); cols.append(v)
    cyc = []
    for (u, w) in L.basis():
        word = ('x' * u if u >= 0 else 'X' * (-u)) + ('y' * w if w >= 0 else 'Y' * (-w))
        v, q = lift(word, (0, 0)); assert q == (0, 0); cyc.append(v)
    return cols, cyc

def inner_orbits(L, P):
    """orbits of <a,h> with type R (a=id) or M (a^4=h), a = t^-1 x y."""
    pts = L.pts(); seen = set(); res = []
    for p in pts:
        if p in seen: continue
        orb, st = {p}, [p]
        while st:
            q = st.pop()
            for w in ('Txy', 'ttt'):
                r = compose_word(P, w, q)
                if r not in orb: orb.add(r); st.append(r)
        seen |= orb
        if all(compose_word(P, 'Txy', q) == q for q in orb): res.append((sorted(orb), 'R'))
        else:
            assert all(compose_word(P, 'TTT' + 'Txy' * 4, q) == q for q in orb)
            res.append((sorted(orb), 'M'))
    return res

def gp_batch(jobs):
    """jobs: list of (cols, cyc).  Returns list of (H1 invariants of W (cokernel minus Z^{N-1}), kernel lattice in Lam-basis)."""
    lines = ['default(parisize, 200000000);']
    for cols, cyc in jobs:
        n = len(cols[0])
        D = 'Mat([' + ';'.join(','.join(str(c[i]) for c in cols) for i in range(n)) + '])'
        M = 'Mat([' + ';'.join(','.join(str(c[i]) for c in cols + cyc) for i in range(n)) + '])'
        lines.append('D=%s; M=%s; s=matsnf(D); K=matkerint(M); ' % (D, M) +
                     'Kp=if(#K, mathnf(Mat(vector(#K,j,[K[%d,j],K[%d,j]]~))), []); ' % (len(cols) + 1, len(cols) + 2) +
                     'print([%d, matrank(D), select(x->x>1, s), Kp]);' % n)
    src = '\n'.join(lines) + '\nquit\n'
    r = subprocess.run(['gp', '-q', '-f'], input=src, capture_output=True, text=True, timeout=110)
    return r.stdout.strip().split('\n'), r.stderr

def analyse(d, maxc, only=None, verbose=False):
    N = 9 * d; res = []
    for (A, B, C) in hnf_lattices(N):
        L = Lat(A, B, C)
        if not L.member(9 * H2V[0], 9 * H2V[1]) or L.order(H2V) != 9: continue
        o = L.order(H1V)
        if (5 * o) % d: continue
        if only and (A, B, C) != only: continue
        cands = cover_candidates(L, o, maxc)
        if not cands: continue
        jobs, meta = [], []
        for blocks, lab, choice, P, cones in cands:
            orbs = inner_orbits(L, P)
            cols, cyc = chain_data(L, P, None, None, None, orbs)
            jobs.append((cols, cyc)); meta.append((cones, [(len(o_), t_) for o_, t_ in orbs]))
        for i in range(0, len(jobs), 40):
            outs, err = gp_batch(jobs[i:i + 40])
            assert len(outs) == len(jobs[i:i + 40]), err[:500]
            for (cones, orbs), line in zip(meta[i:i + 40], outs):
                n3N, rk, tors, Kp = eval(line.replace('Mat(', '(').replace(';', '],['), {})  if False else parse(line)
                rank_H1 = n3N - rk - (N - 1)
                lam = None
                if Kp and len(Kp) == 1:
                    al, be = Kp[0]
                    lam = (al * A, al * B + be * C)
                q = abs(lam[0] * H2V[1] - lam[1] * H2V[0]) // d if lam else None
                p1 = abs(lam[0] * H1V[1] - lam[1] * H1V[0]) * o // N if lam else None
                res.append(dict(lat=(A, B, C), o=o, cones=cones, orbs=orbs, H1rank=rank_H1, tors=tors,
                                lam=lam, q=q, lam_dot_h1=p1))
    return res

def parse(line):
    # line like [27, 20, [3, 3], [1, 0; 0, 2]] or [.., .., [], [3; -2]]  (PARI matrix print)
    body = line.strip()[1:-1]
    i1 = body.index(','); n = int(body[:i1]); rest = body[i1 + 1:]
    i2 = rest.index(','); rk = int(rest[:i2]); rest = rest[i2 + 1:].strip()
    j = rest.index(']'); tors = [int(x) for x in rest[1:j].split(',') if x.strip()]
    mat = rest[j + 1:].strip().lstrip(',').strip()
    Kp = []
    if mat.startswith('Mat(') or mat.startswith('['):
        m = mat.replace('Mat(', '').replace(')', '').strip()[1:-1]
        rows = [[int(x) for x in r.split(',')] for r in m.split(';')]
        if rows and rows[0]:
            Kp = [tuple(rows[r][c] for r in range(len(rows))) for c in range(len(rows[0]))]
    return n, rk, tors, Kp
