#!/usr/bin/env python3
"""Exploratory grid search (floating point, NOT a certificate) for base
fibres x0 and base paths along which the straight chords of the cusp pair
and of the two fold pairs are never crossed by a third puncture.

Labels: roots of p(t) = x labelled by continuation from x = 0 along straight
segments (hub labelling; at x = 0: 0 -> t=0, 1 -> -rho, 2 -> -rho zeta,
3 -> -rho zeta^2).  Crossing the ray {r c_j : r > 1} beyond a critical value
c_j of p applies the transposition pi_j to the labels carried by a path.
State = (grid node, carried pair of hub labels).  An edge is blocked for a
carried pair if a third puncture crosses the open chord (sign change of
G_k with chord parameter in (0,1) at either end) or passes within a small
distance of a critical value of p.
Worker SI-crossed-corridor, 21 Sep 2026.
"""
import sys, itertools, collections
import numpy as np
from si_explore import qcoef, roots_at, match, CRIT, ZETA, seg_intersect

RHO = 4 ** (1/3)
T0 = np.array([0, -RHO, -RHO*ZETA, -RHO*ZETA**2])
PI = {0: (0, 1), 1: (0, 2), 2: (0, 3)}        # transposition at c_j in hub labels
PAIR0 = {0: frozenset((0, 1)), 1: frozenset((0, 2)), 2: frozenset((0, 3))}

def build_grid(L=7.0, h=0.05, qc=None, exclude=0.12):
    xs = np.arange(-L, L + h/2, h); n = len(xs)
    X = xs[None, :] + 1j * xs[:, None]
    roots = np.full((n, n, 4), np.nan + 0j); valid = np.zeros((n, n), bool)
    for i in range(n):
        for j in range(n):
            if min(abs(X[i, j] - CRIT[k][0]) for k in range(3)) > exclude:
                valid[i, j] = True
    # BFS labelling from the origin node
    i0 = j0 = int(round(L / h))
    r = roots_at(X[i0, j0]); lab = np.array([r[np.argmin(abs(r - t))] for t in T0])
    roots[i0, j0] = lab; done = np.zeros((n, n), bool); done[i0, j0] = True
    dq = collections.deque([(i0, j0)])
    def crosses_cut(a, b):
        for k in range(3):
            c = CRIT[k][0]
            # segment a-b vs ray c -> 3c (long enough for the grid)
            if seg_intersect(a, b, c, 3 * c): return True
        return False
    while dq:
        i, j = dq.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if not (0 <= a < n and 0 <= b < n) or done[a, b] or not valid[a, b]: continue
            if crosses_cut(X[i, j], X[a, b]): continue
            roots[a, b] = match(roots[i, j], roots_at(X[a, b])); done[a, b] = True; dq.append((a, b))
    Y = np.polyval(qc, roots)
    return xs, X, roots, Y, valid & done

def chord_data(Y, pair):
    a, b = sorted(pair)
    out = {}
    for k in range(4):
        if k in pair: continue
        z = (Y[..., k] - Y[..., a]) * np.conj(Y[..., b] - Y[..., a])
        out[k] = (np.imag(z), np.real(z) / abs(Y[..., b] - Y[..., a]) ** 2)
    return out

def reachable(j, X, Y, ok, qc):
    """BFS over (node, carried pair) from the node nearest c_j.  Returns dict state->parent."""
    n = X.shape[0]
    cd = {p: chord_data(Y, p) for p in map(frozenset, itertools.combinations(range(4), 2))}
    def blocked(p, i1, j1, i2, j2):
        for k, (G, Lm) in cd[p].items():
            if G[i1, j1] * G[i2, j2] < 0 and ((0 < Lm[i1, j1] < 1) or (0 < Lm[i2, j2] < 1)): return True
        return False
    c = CRIT[j][0]
    d = abs(X - c); d[~ok] = np.inf
    i0, j0 = np.unravel_index(np.argmin(d), d.shape)
    start = (i0, j0, PAIR0[j])
    parent = {start: None}; dq = collections.deque([start])
    while dq:
        i, jj, p = dq.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, jj + dj
            if not (0 <= a < n and 0 <= b < n) or not ok[a, b]: continue
            p2 = p
            for k in range(3):
                if seg_intersect(X[i, jj], X[a, b], CRIT[k][0], 3 * CRIT[k][0]):
                    u, v = PI[k]; p2 = frozenset((u if e == v else v if e == u else e) for e in p2)
            # chord test uses hub labels on both sides; the carried pair changes only across the cut,
            # where the two labellings differ by the transposition: test with p on the near side and p2 on far side
            if p2 == p:
                if blocked(p, i, jj, a, b): continue
            else:
                # across a cut: require the chord to be uncrossed on both sides locally (conservative)
                if blocked(p, i, jj, i, jj) or blocked(p2, a, b, a, b): continue
            st = (a, b, p2)
            if st in parent: continue
            parent[st] = (i, jj, p); dq.append(st)
    return parent, start

def tree_ok(pairs, Y0):
    edges = [tuple(sorted(p)) for p in pairs]
    if len(set(edges)) < 3: return False
    adj = {v: set() for v in range(4)}
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    seen, st = set(), [0]
    while st:
        v = st.pop()
        if v in seen: continue
        seen.add(v); st.extend(adj[v])
    if len(seen) < 4: return False
    for e, f in itertools.combinations(edges, 2):
        if seg_intersect(Y0[e[0]], Y0[e[1]], Y0[f[0]], Y0[f[1]]): return False
    return True

if __name__ == '__main__':
    lam = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
    qc = qcoef(lam)
    xs, X, roots, Y, ok = build_grid(h=h, qc=qc)
    n = len(xs); print(f"lam={lam} grid {n}x{n} h={h}, labelled nodes {ok.sum()}")
    R = {}; S = {}
    for j in range(3):
        R[j], S[j] = reachable(j, X, Y, ok, qc)
        pairs_seen = collections.Counter(p for (_, _, p) in R[j])
        print(f"  from c_{j}: reachable states {len(R[j])}; carried pairs: {dict((tuple(sorted(p)), c) for p, c in pairs_seen.items())}")
    # candidates: nodes with reachable pairs forming a non-crossing spanning tree
    bynode = {j: collections.defaultdict(list) for j in range(3)}
    for j in range(3):
        for (i, jj, p) in R[j]: bynode[j][(i, jj)].append(p)
    cands = []
    for node in set(bynode[0]) & set(bynode[1]) & set(bynode[2]):
        i, jj = node
        for p0 in bynode[0][node]:
            for p1 in bynode[1][node]:
                for p2 in bynode[2][node]:
                    if tree_ok((p0, p1, p2), Y[i, jj]):
                        cands.append((X[i, jj], tuple(sorted(p0)), tuple(sorted(p1)), tuple(sorted(p2))))
    print("candidate base points (x0, pairs):", len(cands))
    # summarize by pair pattern and show a few, preferring far from critical values and small |x0|
    pat = collections.Counter(c[1:] for c in cands)
    print("  patterns:", dict(pat))
    cands.sort(key=lambda c: abs(c[0]))
    for c in cands[:12]: print("   ", c)
    np.save('region_cands.npy', np.array([[c[0]] for c in cands]))

def extract_path(parent, state):
    """Return the list of grid nodes from the start state to `state`."""
    out = []
    while state is not None:
        out.append(state); state = parent[state]
    return out[::-1]

def verify_polyline(j, poly, qc, n=200):
    """Independent check with si_explore.track along the polyline from CRIT[j] (prepended)."""
    from si_explore import track, crossings
    path = [CRIT[j][0]] + list(poly)
    labs, pts, pair = track(path, qc, n=n, crit=j)
    cr = crossings(labs, pts, pair, qc)
    return pair, labs[-1], cr, labs

def node_margin(Y, pair, roots):
    """Scale-free margin per grid node for a carried pair: min over third punctures of
    sin(angle between chord and Y_k - Y_a) when the chord parameter is in [-0.1, 1.1] (else 1),
    also min over sheets of |Y_i - Y_j| / (1 + max|Y|) and root separation (for regularity)."""
    a, b = sorted(pair)
    ch = Y[..., b] - Y[..., a]
    m = np.ones(Y.shape[:-1])
    for k in range(4):
        if k in pair: continue
        z = (Y[..., k] - Y[..., a]) * np.conj(ch)
        lam = np.real(z) / abs(ch) ** 2
        sin_ = abs(np.imag(z)) / (abs(ch) * abs(Y[..., k] - Y[..., a]))
        sin2 = abs(np.imag(z)) / (abs(ch) * abs(Y[..., k] - Y[..., b]))
        val = np.where((lam > -0.1) & (lam < 1.1), np.minimum(sin_, sin2), 1.0)
        m = np.minimum(m, val)
    sep = np.full(Y.shape[:-1], np.inf)
    for i in range(4):
        for j in range(i + 1, 4):
            sep = np.minimum(sep, abs(Y[..., i] - Y[..., j]) / (1 + abs(Y).max(axis=-1)))
    return np.minimum(m, 4 * sep)

def widest_path(j, X, Y, roots, ok, target_node, target_pair, all_states=False):
    """Bottleneck Dijkstra over (node, carried pair): maximize the minimum node margin along the path."""
    import heapq
    n = X.shape[0]
    allpairs = list(map(frozenset, itertools.combinations(range(4), 2)))
    marg = {p: node_margin(Y, p, roots) for p in allpairs}
    cd = {p: chord_data(Y, p) for p in allpairs}
    def blocked(p, i1, j1, i2, j2):
        for k, (G, Lm) in cd[p].items():
            if G[i1, j1] * G[i2, j2] < 0 and ((0 < Lm[i1, j1] < 1) or (0 < Lm[i2, j2] < 1)): return True
        return False
    c = CRIT[j][0]; d = abs(X - c); d[~ok] = np.inf
    i0, j0 = np.unravel_index(np.argmin(d), d.shape)
    start = (i0, j0, PAIR0[j]); best = {start: np.inf}; parent = {start: None}
    heap = [(-np.inf, start)]
    while heap:
        negw, (i, jj, p) = heapq.heappop(heap)
        w = -negw
        if (not all_states) and (i, jj, p) == (target_node[0], target_node[1], target_pair): break
        if w < best.get((i, jj, p), -1): continue
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, jj + dj
            if not (0 <= a < n and 0 <= b < n) or not ok[a, b]: continue
            p2 = p
            for k in range(3):
                if seg_intersect(X[i, jj], X[a, b], CRIT[k][0], 3 * CRIT[k][0]):
                    u, v = PI[k]; p2 = frozenset((u if e == v else v if e == u else e) for e in p2)
            if p2 == p:
                if blocked(p, i, jj, a, b): continue
            else:
                if blocked(p, i, jj, i, jj) or blocked(p2, a, b, a, b): continue
            w2 = min(w, marg[p2][a, b], marg[p][i, jj])
            st = (a, b, p2)
            if w2 > best.get(st, -1):
                best[st] = w2; parent[st] = (i, jj, p); heapq.heappush(heap, (-w2, st))
    if all_states: return best, parent
    tgt = (target_node[0], target_node[1], target_pair)
    return (best.get(tgt), extract_path(parent, tgt) if tgt in parent else None)
