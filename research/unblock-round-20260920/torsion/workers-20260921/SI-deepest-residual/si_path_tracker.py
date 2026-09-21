#!/usr/bin/env python3
"""Numeric (exploratory, NOT a certificate) corridor search along straight
segment paths in the x-plane from each of the three critical values
-3 zeta^k (k=0: A_2k point at t=-1; k=1,2: folds at -zeta, -zeta^2) to a
common base point x0, for p = t^4 + 4t and real q.

For each path the four roots are tracked continuously; the two roots that
coalesce at the critical point are the chord pair.  Along the path we test
whether either other puncture crosses the straight chord (Im lambda changes
sign with Re lambda in [0,1]).  At x0 we record the chord endpoints (as root
labels of p(t)=x0) and test the star/tree conditions: the three chords form a
tree on the 4 punctures and are pairwise disjoint except at shared endpoints.
Worker SI-deepest-residual, 21 Sep 2026."""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
from sympy import Poly
from deepest_separation_directions import T
ZETA = np.exp(2j*np.pi/3)

def track(qc, path, pair_seed):
    """path: array of x values (start near a critical value).  pair_seed: the
    two t-roots at path[0] forming the chord.  Returns (ok, info, endpoints)."""
    roots = np.roots([1, 0, 0, 4, -path[0]])
    # label: order roots so that indices 0,1 are the chord pair
    idx = [int(np.argmin(abs(roots - z))) for z in pair_seed]
    assert idx[0] != idx[1]
    order = idx + [i for i in range(4) if i not in idx]
    cur = roots[order]
    crossings = []; prev = None; minim = np.inf
    for x in path[1:]:
        new = np.roots([1, 0, 0, 4, -x])
        # match by nearest (greedy); path steps are small
        used = set(); nxt = np.zeros(4, complex)
        for i in range(4):
            dists = [abs(new[j] - cur[i]) if j not in used else np.inf for j in range(4)]
            j = int(np.argmin(dists)); used.add(j); nxt[i] = new[j]
        cur = nxt
        Y = np.polyval(qc, cur)
        lam = [(Y[j] - Y[0]) / (Y[1] - Y[0]) for j in (2, 3)]
        for j, l in enumerate(lam):
            minim = min(minim, abs(l.imag))
            if prev is not None and np.sign(prev[j].imag) != np.sign(l.imag) and -0.02 <= l.real <= 1.02:
                crossings.append((complex(x), j + 2, complex(l)))
        prev = lam
    return crossings, minim, cur

def segments_disjoint(A, B, C, D, tol=1e-9):
    """Do segments AB and CD (complex endpoints) intersect other than at a shared endpoint?"""
    shared = [u for u in (A, B) for v in (C, D) if abs(u - v) < tol]
    def cross(o, a, b): return ((a - o) * np.conj(b - o)).imag
    d1, d2 = cross(A, B, C), cross(A, B, D); d3, d4 = cross(C, D, A), cross(C, D, B)
    if shared:
        # collinear overlap check only
        if abs(d1) < tol and abs(d2) < tol:
            return False
        return True
    return not (d1 * d2 < 0 and d3 * d4 < 0)

def try_base(q, x0, nsteps=6000, eps=1e-4):
    qc = [complex(c) for c in Poly(q, T).all_coeffs()]
    results = []; chords = []
    for k in range(3):
        xc = -3 * ZETA**k
        # seed: at x = xc + eps*(x0-xc)/|x0-xc| the two coalescing roots are nearest to -zeta^k
        direction = (x0 - xc) / abs(x0 - xc)
        xs = xc + direction * eps
        r0 = np.roots([1, 0, 0, 4, -xs])
        near = sorted(r0, key=lambda z: abs(z + ZETA**k))[:2]
        path = xs + (x0 - xs) * np.linspace(0, 1, nsteps)
        cr, minim, cur = track(qc, path, near)
        Y = np.polyval(qc, cur)
        chords.append((Y[0], Y[1]))
        results.append((k, len(cr), minim, cr[:2]))
    # tree test at x0: endpoints labelled by nearest root of p(t)=x0
    rts = np.roots([1, 0, 0, 4, -x0])
    lab = lambda y: int(np.argmin([abs(np.polyval(qc, r) - y) for r in rts]))
    edges = [(lab(a), lab(b)) for a, b in chords]
    verts = set(v for e in edges for v in e)
    # tree on 4 vertices: 3 edges, connected, no repeated edge
    def connected(edges):
        adj = {v: set() for v in range(4)}
        for a, b in edges: adj[a].add(b); adj[b].add(a)
        seen = {0}; stack = [0]
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if w not in seen: seen.add(w); stack.append(w)
        return len(seen) == 4
    tree = connected(edges) and len(set(frozenset(e) for e in edges)) == 3 and all(a != b for a, b in edges)
    disj = all(segments_disjoint(*chords[i], *chords[j]) for i in range(3) for j in range(i + 1, 3))
    return results, edges, tree, disj

if __name__ == '__main__':
    from si_residual_folds import residual_member
    import sympy
    lam = sympy.Rational(sys.argv[1]) if len(sys.argv) > 1 else sympy.Integer(3)
    q, *_ = residual_member(5, lam=lam)
    print(f"s=5 member lam={lam}: q={q}")
    for x0 in [0, -1, -2, -2.8, 1, 2, 1j, -1j, 0.5+0.5j, -1+1j, 3, -0.5]:
        res, edges, tree, disj = try_base(q, complex(x0))
        summary = " ".join(f"k{k}:cross={n},min|Im|={m:.2g}" for k, n, m, _ in res)
        print(f"  x0={x0!s:>12}: {summary} | edges={edges} tree={tree} disjoint={disj}"
              + ("  <== ALL OK" if tree and disj and all(n == 0 for _, n, _, _ in res) else ""))

# ---------------------------------------------------------------- order test
def track_labels(qc, path, pair_seed):
    """Like track() but returns, for each crossing, the FINAL label (index of
    the root of p(t)=path[-1]) of the crossing puncture, plus chord endpoints' labels."""
    roots = np.roots([1, 0, 0, 4, -path[0]])
    idx = [int(np.argmin(abs(roots - z))) for z in pair_seed]
    order = idx + [i for i in range(4) if i not in idx]
    cur = roots[order]; crossings = []; prev = None
    for x in path[1:]:
        new = np.roots([1, 0, 0, 4, -x]); used = set(); nxt = np.zeros(4, complex)
        for i in range(4):
            dists = [abs(new[j] - cur[i]) if j not in used else np.inf for j in range(4)]
            j = int(np.argmin(dists)); used.add(j); nxt[i] = new[j]
        cur = nxt; Y = np.polyval(qc, cur)
        lam = [(Y[j] - Y[0]) / (Y[1] - Y[0]) for j in (2, 3)]
        for j, l in enumerate(lam):
            if prev is not None and np.sign(prev[j].imag) != np.sign(l.imag) and 0 <= l.real <= 1:
                crossings.append(j + 2)
        prev = lam
    rts = np.roots([1, 0, 0, 4, -path[-1]])
    lab = lambda z: int(np.argmin(abs(rts - z)))
    return [lab(cur[0]), lab(cur[1])], [lab(cur[c]) for c in crossings]

def order_test(q, x0, nsteps=6000, eps=1e-6):
    qc = [complex(c) for c in Poly(q, T).all_coeffs()]
    data = []
    for k in range(3):
        xc = -3 * ZETA**k; direction = (x0 - xc) / abs(x0 - xc); xs = xc + direction * eps
        r0 = np.roots([1, 0, 0, 4, -xs]); near = sorted(r0, key=lambda z: abs(z + ZETA**k))[:2]
        path = xs + (x0 - xs) * np.linspace(0, 1, nsteps)
        data.append(track_labels(qc, path, near))
    (cusp, cusp_cr), f1, f2 = data
    ok_orders = []
    for first, second in ((1, 2), (2, 1)):
        acq = set(cusp); e1, c1 = data[first]; e2, c2 = data[second]
        if len(set(e1) & acq) != 1 or not set(c1) <= acq: continue
        acq |= set(e1)
        if len(set(e2) & acq) != 1 or not set(c2) <= acq: continue
        ok_orders.append((first, second))
    return data, ok_orders

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'order':
    from si_residual_folds import residual_member
    import sympy
    q, *_ = residual_member(5, lam=sympy.Rational(sys.argv[1]))
    for x0 in [0, -1, -2, 1, 2, 1j, -1j, 2j, -2j, 1+1j, 1-1j, -1+1j, -1-1j, 3, -0.5, 0.5j, 4, -4, 3+3j, -3+3j, 3-3j, -3-3j]:
        data, ok = order_test(q, complex(x0))
        print(f"  x0={x0!s:>10}: cusp={data[0]} fold1={data[1]} fold2={data[2]}  order-compatible={ok}")
