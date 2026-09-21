#!/usr/bin/env python3
"""Exploratory (floating point, NOT a certificate) chord-crossing scan for
p = t^4 + 4t, q = q_lam along piecewise-linear base paths.

For a path from a critical value c (cusp -3 or folds -3 zeta^k) the two
coalescing sheets are tracked; a crossing is a sign change of
G_k = Im[(Y_k - Y_a) conj(Y_b - Y_a)] with chord parameter in (0,1).
Worker SI-crossed-corridor, 21 Sep 2026.
"""
import sys, itertools
import numpy as np

ZETA = np.exp(2j*np.pi/3)
CRIT = {0: (-3.0+0j, -1.0+0j), 1: (-3*ZETA, -ZETA), 2: (-3*ZETA**2, -ZETA**2)}  # (x-value, t-value)

def qcoef(lam):
    # q = t^10 + 10t^7 + 30t^4 + 20t + lam(t^6+6t^3) + (6lam-20)t^2 ; highest first
    c = np.zeros(11); c[0] = 1; c[3] = 10; c[4] = lam; c[6] = 30; c[7] = 6*lam; c[8] = 6*lam-20; c[9] = 20
    return c

def roots_at(x):
    return np.roots([1, 0, 0, 4, -x])

def match(old, new):
    best, bp = None, None
    for perm in itertools.permutations(range(4)):
        d = sum(abs(old[i] - new[perm[i]]) for i in range(4))
        if best is None or d < best: best, bp = d, perm
    return np.array([new[bp[i]] for i in range(4)])

def track(path, qc, n=400, eps=1e-6, crit=None):
    """path: list of complex x-vertices, path[0] is a critical value (if crit given).
    Returns (ts_list, taus, pair) with consistent labels; pair = indices of coalescing sheets."""
    pts = []
    for a, b in zip(path[:-1], path[1:]):
        for k in range(n):
            pts.append(a + (b - a) * k / n)
    pts.append(path[-1])
    if crit is not None:
        pts[0] = path[0] + (path[1] - path[0]) * eps
    labs = [roots_at(pts[0])]
    pair = None
    if crit is not None:
        tc = CRIT[crit][1]
        order = np.argsort(abs(labs[0] - tc))
        pair = (order[0], order[1])
    for x in pts[1:]:
        r = roots_at(x)
        new = match(labs[-1], r)
        # coarse-step guard (exploration only): flag if a step is large relative to root separation
        disp = max(abs(new - labs[-1])); sep = min(abs(new[i] - new[j]) for i in range(4) for j in range(i+1, 4))
        if disp > 0.3 * sep:
            track.warnings += 1
        labs.append(new)
    return np.array(labs), np.array(pts), pair

track.warnings = 0

def crossings(labs, pts, pair, qc):
    a, b = pair
    Y = np.polyval(qc, labs)                       # shape (N,4)
    out = []
    others = [k for k in range(4) if k not in pair]
    for k in others:
        G = np.imag((Y[:, k] - Y[:, a]) * np.conj(Y[:, b] - Y[:, a]))
        L = np.real((Y[:, k] - Y[:, a]) * np.conj(Y[:, b] - Y[:, a])) / abs(Y[:, b] - Y[:, a])**2
        for i in range(1, len(G)):
            if G[i-1] * G[i] < 0:
                w = G[i-1] / (G[i-1] - G[i]); lam_ = L[i-1] + w * (L[i] - L[i-1])
                if 0 < lam_ < 1:
                    out.append((i, k, float(lam_), pts[i]))
    return out

def min_margin(labs, pair, qc):
    """min over path and other punctures of |G_k| / |chord| where chord param in [0,1] (else inf)."""
    a, b = pair; Y = np.polyval(qc, labs); m = np.inf
    for k in range(4):
        if k in pair: continue
        G = np.imag((Y[:, k] - Y[:, a]) * np.conj(Y[:, b] - Y[:, a])) / abs(Y[:, b] - Y[:, a])
        L = np.real((Y[:, k] - Y[:, a]) * np.conj(Y[:, b] - Y[:, a])) / abs(Y[:, b] - Y[:, a])**2
        mask = (L > -0.05) & (L < 1.05)
        if mask.any(): m = min(m, abs(G[mask]).min())
    return m

def seg_intersect(p1, p2, p3, p4):
    def cross(o, a, b): return np.imag((a - o) * np.conj(b - o))
    d1, d2 = cross(p3, p4, p1), cross(p3, p4, p2); d3, d4 = cross(p1, p2, p3), cross(p1, p2, p4)
    return (d1 * d2 < 0) and (d3 * d4 < 0)

def tree_check(x0, paths, qc, n=400):
    """paths: dict j -> list of x-vertices from CRIT[j][0] to x0. Returns report dict."""
    rep = {}
    r0 = roots_at(x0); Y0 = np.polyval(qc, r0)
    pairs = {}
    for j, path in paths.items():
        labs, pts, pair = track(path, qc, n=n, crit=j)
        cr = crossings(labs, pts, pair, qc)
        # identify the pair at x0 in terms of r0 indices
        fin = labs[-1]
        idx = tuple(sorted(int(np.argmin(abs(r0 - fin[i]))) for i in pair))
        pairs[j] = idx
        rep[j] = dict(pair=idx, ncross=len(cr), cross=[(k_, round(l_, 3), complex(round(x_.real, 3), round(x_.imag, 3)),
                       int(np.argmin(abs(r0 - labs[-1][k_])))) for (_, k_, l_, x_) in cr],
                      margin=min_margin(labs, pair, qc))
    # spanning tree test
    edges = list(pairs.values()); verts = set(v for e in edges for v in e)
    adj = {v: set() for v in range(4)}
    for a_, b_ in edges: adj[a_].add(b_); adj[b_].add(a_)
    seen = set(); stack = [0]
    while stack:
        v = stack.pop()
        if v in seen: continue
        seen.add(v); stack.extend(adj[v])
    spanning = (len(seen) == 4 and len(set(edges)) == 3)
    disjoint = True
    for e, f in itertools.combinations(edges, 2):
        if seg_intersect(Y0[e[0]], Y0[e[1]], Y0[f[0]], Y0[f[1]]): disjoint = False
        # shared endpoint: check the other endpoints are not collinear-overlapping (ignored; generic)
    rep['tree'] = spanning and disjoint; rep['spanning'] = spanning; rep['disjoint'] = disjoint
    rep['roots_x0'] = r0
    return rep

if __name__ == '__main__':
    lam = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    qc = qcoef(lam)
    print(f"lam={lam}")
    # [A] replay W2: rays to x0 = 0
    rep = tree_check(0j, {j: [CRIT[j][0], 0j] for j in range(3)}, qc, n=2000)
    for j in range(3): print("  ray", j, rep[j])
    print("  tree:", rep['tree'])
    # [B] grid scan of base points with straight paths
    print("grid scan: x0, per-path ncross (cusp,f1,f2), tree?")
    good = []
    for re_ in np.arange(-6, 6.01, 1.0):
        for im_ in np.arange(-6, 6.01, 1.0):
            x0 = complex(re_, im_)
            if min(abs(x0 - CRIT[j][0]) for j in range(3)) < 0.3: continue
            rep = tree_check(x0, {j: [CRIT[j][0], x0] for j in range(3)}, qc, n=300)
            nc = tuple(rep[j]['ncross'] for j in range(3))
            if rep['tree'] and nc == (0, 0, 0): good.append(x0)
            print(f"  x0={x0}: ncross={nc} pairs={[rep[j]['pair'] for j in range(3)]} tree={rep['tree']} margins={[round(rep[j]['margin'],3) for j in range(3)]}")
    print("straight-path uncrossed tree base points:", good)
