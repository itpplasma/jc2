#!/usr/bin/env python3
"""Independent oracle (reviewer, no Sage/GAP): numeric braid monodromy of a
parametrized plane curve (x,y) = (X(t), Y(t)) with deg X = 3, transported
directly on permutation tuples by Hurwitz moves; brute-force search of
transitive reps pi_1(C^2 \\ S) -> S_mu with a given meridian cycle type;
local-group fixed points at each singular fibre.

Conventions: fibre base point at -i*infinity, loops x_j with vertical tails,
ordered by real part; path product g*h = first g then h (right actions);
big loop = x_n ... x_1.  A swap of adjacent points: the LOWER point keeps its
loop, the upper one is fixed by big-loop invariance.
usage: oracle_hurwitz.py L5|B4
"""
import sys, itertools
import numpy as np

CURVES = {
    # name: (X coeffs high->low, Y poly as function, mu, meridian cycle type, crit values)
    'L5': ([1, 0, -3, 0], lambda t: t**5 - 2.5*t**4 + 5*t**2 - 5*t, 6, (3,),
           {'A4': -2.0, 'node': 11/8, 'A2': 2.0}),
    'B4': ([1, 0, -3, 0], lambda t: t**4 - 2*t**2, 4, (2,),
           {'A2a': -2.0, 'node': 0.0, 'A2b': 2.0}),
}
name = sys.argv[1]
XC, YF, MU, MTYPE, CRIT = CURVES[name]
XB = 0.37 - 3.1j  # generic base point in x-plane (off the symmetry axis)


def troots(x):
    c = list(XC); c[-1] -= x
    return np.roots(c)


def match(prev, new):
    best = None
    for p in itertools.permutations(range(3)):
        s = sum(abs(prev[i] - new[p[i]]) for i in range(3))
        if best is None or s < best[0]:
            best = (s, p)
    return np.array([new[best[1][i]] for i in range(3)])


def track(path):
    """path: list of x values (fine). returns list of (t-roots) tracked."""
    ts = [troots(path[0])]
    for k in range(1, len(path)):
        # adaptive subdivision
        x0, x1 = path[k - 1], path[k]
        n = 1
        while True:
            ok = True; cur = ts[-1]; out = []
            for j in range(1, n + 1):
                nr = match(cur, troots(x0 + (x1 - x0) * j / n))
                sep = min(abs(cur[a] - cur[b]) for a in range(3) for b in range(a))
                if max(abs(nr - cur)) > 0.2 * sep:
                    ok = False; break
                out.append(nr); cur = nr
            if ok:
                ts.extend(out); break
            n *= 2
            if n > 2**14:
                raise RuntimeError('step failure')
    return ts


def events(ts):
    """Hurwitz events along tracked fibre: list of (pos, left_is_lower)."""
    ev = []
    ys = [YF(t) for t in ts]
    order = list(np.argsort([y.real for y in ys[0]]))
    for k in range(1, len(ys)):
        new = list(np.argsort([y.real for y in ys[k]]))
        while order != new:
            # bubble one adjacent swap at a time
            for i in range(2):
                a, b = order[i], order[i + 1]
                if new.index(a) > new.index(b):
                    ym = (ys[k - 1] + ys[k]) / 2
                    ev.append((i, ym[a].imag < ym[b].imag))
                    order[i], order[i + 1] = b, a
                    break
    return ev, order, ys


def comp(g, h):  # first g then h
    return tuple(h[g[k]] for k in range(len(g)))


def inv(g):
    r = [0] * len(g)
    for i, j in enumerate(g):
        r[j] = i
    return tuple(r)


def apply_ev(perms, ev):
    p = list(perms)
    for i, lower in ev:
        pa, pb = p[i], p[i + 1]
        if lower:
            p[i], p[i + 1] = comp(comp(inv(pa), pb), pa), pa
        else:
            p[i], p[i + 1] = pb, comp(comp(pb, pa), inv(pb))
    return tuple(p)


def seg(a, b, n=400):
    return [a + (b - a) * s / n for s in range(n + 1)]


DELTA = 0.02
loops, paths_in = {}, {}
for zn, c in CRIT.items():
    u = (XB - c) / abs(XB - c)
    p0 = c + DELTA * u
    ang0 = np.angle(u)
    circ = [c + DELTA * np.exp(1j * (ang0 + 2 * np.pi * s / 800)) for s in range(801)]
    pin = seg(XB, p0)
    ts_in = track(pin)
    ev_in, ord_in, ys_in = events(ts_in)
    ts_loop = track(pin + circ[1:] + seg(p0, XB)[1:])
    ev_loop, ord_loop, _ = events(ts_loop)
    ev_c, _, _ = events(track(circ))
    expsum = sum(1 if lw else -1 for _, lw in ev_c)
    loops[zn] = ev_loop
    # colliding pair at the circle start: closest pair of fibre points
    yend = ys_in[-1]
    pos = {pt: i for i, pt in enumerate(ord_in)}
    pair = min(((a, b) for a in range(3) for b in range(a)),
               key=lambda ab: abs(yend[ab[0]] - yend[ab[1]]))
    ip = sorted(pos[q] for q in pair)
    paths_in[zn] = (ev_in, ip)
    print(zn, 'c=%.4f' % c, 'circle events', len(ev_c), 'signed', expsum,
          'loop events', len(ev_loop), 'colliding positions', ip,
          'sep %.2e' % abs(yend[pair[0]] - yend[pair[1]]))

# brute force transitive reps with meridian of type MTYPE
elts = []
for g in itertools.permutations(range(MU)):
    seen, cyc = set(), []
    for s in range(MU):
        if s in seen: continue
        l, k = 0, s
        while k not in seen:
            seen.add(k); k = g[k]; l += 1
        if l > 1: cyc.append(l)
    if tuple(sorted(cyc)) == MTYPE:
        elts.append(g)
print('meridian candidates', len(elts))


def transitive(gs):
    orb, fr = {0}, [0]
    while fr:
        k = fr.pop()
        for g in gs:
            if g[k] not in orb:
                orb.add(g[k]); fr.append(g[k])
    return len(orb) == MU


sols = []
for trip in itertools.product(elts, repeat=3):
    if all(apply_ev(trip, ev) == trip for ev in loops.values()) and transitive(trip):
        sols.append(trip)
print('transitive solutions (labelled)', len(sols))


def gen_group(gs):
    e = tuple(range(MU)); G = {e}; fr = [e]
    while fr:
        h = fr.pop()
        for g in gs:
            k = comp(h, g)
            if k not in G:
                G.add(k); fr.append(k)
    return G


def canon(trip):
    best = None
    for s in itertools.permutations(range(MU)):
        c = tuple(comp(comp(inv(s), g), s) for g in trip)
        if best is None or c < best: best = c
    return best


classes = {}
for tr in sols:
    classes.setdefault(canon(tr), tr)
print('iso classes', len(classes))
for cl, tr in classes.items():
    G = gen_group(tr)
    print('class: |image| =', len(G), ' gens', tr)
    tot = 0
    for zn, (ev_in, ip) in paths_in.items():
        p = apply_ev(tr, ev_in)
        a, b = p[ip[0]], p[ip[1]]
        mv = {k for k in range(MU) if a[k] != k or b[k] != k}
        fix = MU - len(mv)
        ab = comp(a, b); ba = comp(b, a)
        rel = {'commute': ab == ba, 'aba=bab': comp(ab, a) == comp(ba, b),
               'ababa=babab': comp(comp(ab, ab), a) == comp(comp(ba, ba), b)}
        tot += fix
        print('  ', zn, 'a', a, 'b', b, 'fix', fix, rel)
    print('  sum fix =', tot)
