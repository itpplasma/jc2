# Independent reviewer oracle (numpy, no GAP): exhaustive search of
# rho: pi_1 -> S_n with rho(g1) fixed e-cycle, rho(g2), rho(g3) over the FULL
# class of (e-cycle + fixed points) -- no centralizer-orbit reduction.
# Relators parsed directly from the source presentation files (not hand-copied).
import re, sys, itertools, numpy as np
from math import factorial
R = '/home/ert/proj/jc2/research/coord-20260922/'
def load_ext(path):
    txt = open(path).read()
    body = txt[txt.index('relext := ['):]
    rows = re.findall(r'\[([-0-9,\s]+)\]', body)
    out = []
    for r in rows:
        v = [int(x) for x in r.replace(' ', '').split(',') if x]
        out.append([(v[i], v[i+1]) for i in range(0, len(v), 2)])
    return out
def parse_gap(expr):
    toks = re.findall(r'g[123]|\^-?\d+|[()*]', expr.replace(' ', ''))
    pos = [0]
    def expand(word, k):
        if k >= 0: return word * k
        inv = [(g, -e) for (g, e) in reversed(word)]
        return inv * (-k)
    def prod():
        w = [];
        while True:
            w += factor()
            if pos[0] < len(toks) and toks[pos[0]] == '*': pos[0] += 1; continue
            return w
    def factor():
        t = toks[pos[0]]; pos[0] += 1
        if t == '(':
            w = prod(); assert toks[pos[0]] == ')'; pos[0] += 1
        else:
            w = [(int(t[1]), 1)]
        if pos[0] < len(toks) and toks[pos[0]].startswith('^'):
            w = expand(w, int(toks[pos[0]][1:])); pos[0] += 1
        return w
    w = prod(); assert pos[0] == len(toks), (pos[0], toks)
    return w
def load_L5():
    txt = open(R + 'r3-tube-generation/review-opus/pres_L5.g').read()
    body = txt[txt.index('rels:=[') + 7: txt.rindex(']')]
    parts, depth, cur = [], 0, ''
    for ch in body:
        if ch == ',' and depth == 0: parts.append(cur); cur = ''; continue
        depth += (ch == '(') - (ch == ')'); cur += ch
    parts.append(cur)
    return [parse_gap(p) for p in parts]
def free_reduce(w):
    s = []
    for l in w:
        if s and s[-1][0] == l[0] and s[-1][1] == -l[1]: s.pop()
        else: s.append(l)
    return s
def cycle_class(n, e):
    out = []
    for S in itertools.combinations(range(n), e):
        for rest in itertools.permutations(S[1:]):
            c = (S[0],) + rest; p = list(range(n))
            for i in range(e): p[c[i]] = c[(i + 1) % e]
            out.append(p)
    return np.array(out, dtype=np.int8)
def search(rels, n, e, g1idx=0):
    rels = [free_reduce(w) for w in rels]; rels = [w for w in rels if w]
    C = cycle_class(n, e); N = len(C)
    Cinv = np.argsort(C, axis=1).astype(np.int8)
    g1 = C[g1idx]; g1i = np.argsort(g1)
    # right action (GAP convention): i^(p*q) = (i^p)^q ; state W[k,i] = i^(prefix)
    def ev_batch(w, a1, a2, G3, G3i):  # a1,a2 fixed arrays; G3 batch
        K = len(G3); W = np.tile(np.arange(n, dtype=np.int8), (K, 1))
        for (g, s) in w:
            if g == 3: W = np.take_along_axis(G3 if s > 0 else G3i, W.astype(np.int64), axis=1)
            else:
                a = (a1 if g == 1 else a2) if s > 0 else (np.argsort(a1) if g == 1 else np.argsort(a2))
                W = a[W]
        return np.all(W == np.arange(n), axis=1)
    no3 = [w for w in rels if all(g != 3 for g, _ in w)]
    with3 = [w for w in rels if any(g == 3 for g, _ in w)]
    sols = []; pre = 0
    dummy = C[:1]; dummyi = Cinv[:1]
    for j in range(N):
        g2 = C[j]
        if not all(ev_batch(w, g1, g2, dummy, dummyi)[0] for w in no3): continue
        pre += 1
        mask = np.ones(N, bool)
        for w in with3:
            idx = np.nonzero(mask)[0]
            if len(idx) == 0: break
            mask[idx] = ev_batch(w, g1, g2, C[idx], Cinv[idx])
        for k in np.nonzero(mask)[0]:
            sols.append((j, int(k)))
    # transitivity filter
    trans = []
    for (j, k) in sols:
        gens = [g1, C[j], C[k]]; seen = {0}; st = [0]
        while st:
            x = st.pop()
            for p in gens:
                y = int(p[x])
                if y not in seen: seen.add(y); st.append(y)
        if len(seen) == n: trans.append((j, k))
    return N, pre, len(sols), trans, C
