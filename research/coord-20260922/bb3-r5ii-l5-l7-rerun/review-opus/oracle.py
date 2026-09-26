#!/usr/bin/env python3
"""Reviewer oracle (fresh, independent of search_generic.g and search.py).
- Relators parsed from the pres_L*_x.g TEXT by regex (no GAP, no ExtRepOfObj).
- No centralizer-orbit reduction: g1 fixed to one d-cycle, g2 and g3 each run over the
  FULL class of cycle type d+1^(n-d); pruning only by relators whose generator support
  is {1,2} (filters g2) or {1,3} (filters g3), then all relators on the product.
- numpy batch permutation arithmetic, GAP convention: i^(p*q) = (i^p)^q.
Usage: oracle.py PRESFILE n d
"""
import re, sys, itertools, time
import numpy as np

def parse(path):
    txt = open(path).read()
    body = txt[txt.index("G:=F/[") + 6: txt.rindex("]")]
    rels = []
    for chunk in body.split(","):
        toks = re.findall(r"g\[(\d)\](\^-1)?", chunk)
        w = [(int(i) - 1, -1 if inv else 1) for i, inv in toks]
        # sanity: chunk contains only these tokens, '*', whitespace
        rest = re.sub(r"g\[\d\](\^-1)?|\*|\s", "", chunk)
        assert rest == "", (path, rest)
        rels.append(w)
    return rels

def cls(n, d):
    out = []
    for S in itertools.combinations(range(n), d):
        for tail in itertools.permutations(S[1:]):
            cyc = (S[0],) + tail
            p = list(range(n))
            for a, b in zip(cyc, cyc[1:] + cyc[:1]):
                p[a] = b
            out.append(p)
    return np.array(out, dtype=np.int8)

def ev(word, gens, N, n):
    # gens: list of arrays shape (N or 1, n) and their inverses
    r = np.broadcast_to(np.arange(n, dtype=np.int8), (N, n)).copy()
    for i, e in word:
        q = gens[i][e]
        q = np.broadcast_to(q, (N, n))
        r = np.take_along_axis(q, r.astype(np.intp), axis=1)  # r then q
    return r

def inv(p):
    return np.argsort(p, axis=1).astype(np.int8)

def transitive(ps, n):
    seen, st = {0}, [0]
    while st:
        x = st.pop()
        for p in ps:
            y = int(p[x])
            if y not in seen:
                seen.add(y); st.append(y)
    return len(seen) == n

def main(path, n, d):
    t0 = time.time()
    rels = parse(path)
    C = cls(n, d)
    ident = np.arange(n, dtype=np.int8)
    g1 = C[0:1]
    sup = [frozenset(i for i, _ in w) for w in rels]
    G1 = {1: g1, -1: inv(g1)}
    Cinv = inv(C)
    def ok_mask(rsubset, gens, N):
        m = np.ones(N, bool)
        for w in rsubset:
            m &= (ev(w, gens, N, n) == ident).all(axis=1)
        return m
    N = len(C)
    B = {1: C, -1: Cinv}
    m2 = ok_mask([w for w, s in zip(rels, sup) if s <= {0, 1}], [G1, B, None], N)
    m3 = ok_mask([w for w, s in zip(rels, sup) if s <= {0, 2}], [G1, None, B], N)
    c2, c3 = C[m2], C[m3]
    c3i = inv(c3)
    rest = [w for w, s in zip(rels, sup) if not (s <= {0, 1} or s <= {0, 2})]
    raw, trans = [], []
    for x2 in c2:
        X2 = {1: x2[None], -1: inv(x2[None])}
        m = ok_mask(rest, [G1, X2, {1: c3, -1: c3i}], len(c3))
        for x3 in c3[m]:
            raw.append((x2, x3))
            if transitive([g1[0], x2, x3], n):
                trans.append((x2, x3))
    print(f"{path}: nrels={len(rels)} supports={[sorted(s) for s in sup]} |class|={N} "
          f"g2-survivors={len(c2)} g3-survivors={len(c3)} raw={len(raw)} "
          f"transitive={len(trans)} time={time.time()-t0:.1f}s")
    return raw, trans

if __name__ == "__main__":
    raw, trans = main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
    for x2, x3 in trans[:5]:
        print("  sol g2=", list(x2), " g3=", list(x3))
