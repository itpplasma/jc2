"""Reviewer oracle, independent code path from oracle_gen.py.
Braid events = adjacent swaps of real-part order (sign from imaginary parts), loops transported by the
Artin/Hurwitz substitution (base point at -i*inf, upward cuts), disk groups <x_a,x_b> read at x1 and
re-based on the stem of the carried strand at x0; subgroup = F_3 tested by union-find Stallings folding."""
import numpy as np
def troots(x, prev=None):
    r = np.roots([1, 0, -3, -x])
    if prev is None: return r
    out, rr = [], list(r)
    for p in prev:
        k = int(np.argmin([abs(p - z) for z in rr])); out.append(rr.pop(k))
    return np.array(out)
class Curve:
    def __init__(s, qhigh): s.q = np.array(qhigh, dtype=complex)
    def Y(s, T): return np.polyval(s.q, T)
def minsep(y): return min(abs(y[i] - y[j]) for i in range(3) for j in range(i))
def track(C, path, T):
    """follow labelled t-roots along polyline; return events [(pos_i, sign)] and final T, min sep."""
    ev = []; msep = np.inf
    for xa, xb in zip(path[:-1], path[1:]):
        s, h = 0.0, 1e-3
        while s < 1 - 1e-14:
            h = min(h, 1 - s)
            while True:
                x1 = xa + (xb - xa) * (s + h); T1 = troots(x1, T)
                y0, y1 = C.Y(T), C.Y(T1); sp = minsep(y0)
                dr = y1 - y0
                rel = max(abs(dr[i] - dr[j]) / abs(y0[i] - y0[j]) for i in range(3) for j in range(i))
                if rel < 0.05 and np.max(abs(T1 - T)) < 0.05 * minsep(T):
                    o0, o1 = list(np.argsort(y0.real)), list(np.argsort(y1.real))
                    if o0 == o1: break
                    d = [i for i in range(3) if o0[i] != o1[i]]
                    if len(d) == 2 and d[1] == d[0] + 1 and o0[d[0]] == o1[d[1]]:
                        i = d[0]; L, R = o0[i], o0[i + 1]
                        a = (y0[L] - y0[R]).real; b = (y1[L] - y1[R]).real; lam = a / (a - b)
                        yc = y0 + lam * (y1 - y0)
                        ev.append((i + 1, +1 if yc[L].imag < yc[R].imag else -1)); break
                h /= 2
                if h < 1e-14: raise RuntimeError('underflow')
            T = T1; s += h; msep = min(msep, minsep(y1)); h *= 2
    return ev, T, msep
def red(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def apply_event(w, i, sg):
    """old generator -> word in new basis. ccw (sg=+1): x_i->x_{i+1}, x_{i+1}->x_{i+1} x_i x_{i+1}^-1."""
    if sg > 0: img = {i: [i + 1], i + 1: [i + 1, i, -(i + 1)]}
    else:      img = {i + 1: [i], i: [-i, i + 1, i]}
    out = []
    for a in w:
        g = img.get(abs(a), [abs(a)]); out += g if a > 0 else inv(g)
    return red(out)
def full_F3(gens, n=3):
    """Stallings: fold the flower of gens; subgroup = F_n iff folded graph is one vertex with all n loops."""
    edges = []; nv = 1
    for g in gens:
        cur = 0
        for k, a in enumerate(g):
            nxt = 0 if k == len(g) - 1 else nv
            if nxt: nv += 1
            edges.append((cur, abs(a), nxt) if a > 0 else (nxt, abs(a), cur)); cur = nxt
    par = list(range(nv))
    def f(v):
        while par[v] != v: par[v] = par[par[v]]; v = par[v]
        return v
    changed = True
    while changed:
        changed = False; out, inn = {}, {}
        for (u, a, v) in edges:
            u, v = f(u), f(v)
            for dct, key, val in ((out, (u, a), v), (inn, (v, a), u)):
                if key in dct and f(dct[key]) != f(val): par[f(dct[key])] = f(val); changed = True
                elif key not in dct: dct[key] = val
    verts = {f(v) for e in edges for v in (e[0], e[2])} | {f(0)}
    return len(verts) == 1 and {a for (_, a, _) in edges} == set(range(1, n + 1)), len(verts)
def disk_group(C, x0, path, tc, j0, T0):
    """path from x0 to x1 (near cusp x-value). returns conjugated partner word at x0, info."""
    ev, T1, ms = track(C, path, T0)
    y1 = C.Y(T1); pair = list(np.argsort(abs(T1 - tc))[:2])
    if j0 not in pair: return None, 'carried strand not in local pair'
    k = [i for i in pair if i != j0][0]; third = [i for i in range(3) if i not in pair][0]
    lo, hi = sorted([y1[j0].real, y1[k].real])
    if lo < y1[third].real < hi: return None, 'third strand between pair (disk not standard)'
    rank = lambda y, lab: list(np.argsort(y.real)).index(lab) + 1
    wa, wb = [rank(y1, j0)], [rank(y1, k)]
    for (i, sg) in reversed(ev):          # transport back x1 -> x0: reverse the events
        wa, wb = apply_event(wa, i, -sg), apply_event(wb, i, -sg)
    pj = rank(C.Y(T0), j0); m = len(wa) // 2
    assert len(wa) % 2 == 1 and wa[m] == pj and wa[:m] == inv(wa[m + 1:]), wa
    U = wa[:m]
    return red(inv(U) + wb + U), 'ok minsep %.2e events %s' % (ms, ev)
def H0(C, x0, paths, j0):
    T0 = troots(x0); T0 = T0[np.argsort(C.Y(T0).real)]   # label = real-part rank at x0
    gens = [[j0 + 1]]; info = []
    for tc, path in paths:
        w, msg = disk_group(C, x0, path, tc, j0, T0); info.append(msg)
        if w is None: return None, info
        gens.append(w)
    return (full_F3(gens)[0], gens), info
