#!/usr/bin/env python3
"""Reviewer's own braid-monodromy (Zariski-van Kampen) oracle.

Independent of Sage/sirocco: the fibre of the projection over x is obtained by
tracking the t-roots of Xp(t) = x for the parametrised curve t -> (Xp(t), Yp(t)),
so no plane-curve root finding in y is needed.  Braids are read off from the
real-part order of the fibre points; Artin action on the free group gives the
ZvK relators g_j = beta(g_j).  Output: a GAP file with the presentation.

usage: bm.py NAME PROJ   (PROJ in x, h1, h2; h1: X'=X+2Y,Y'=Y-3X ; h2: X'=X-4Y,Y'=Y+5X)
"""
import sys, itertools, cmath, math
import numpy as np
import sympy as sp
from fractions import Fraction as Fr
from scipy.optimize import linear_sum_assignment

t, x, y = sp.symbols('t x y')
CASES = {'L1': [2, 0, 3, Fr(-9, 5)], 'L2': [2, -2, 3, Fr(1, 3)], 'L3': [2, 2, 0, Fr(-7, 4)],
         'L4': [2, 2, 2, Fr(-5, 2)], 'L5': [2, 2, -2, Fr(1, 2)], 'L6': [2, 0, 0, Fr(-3, 2)],
         'L7': [2, 2, -7, -7], 'L8': [2, -1, -1, -2]}


def curve(name):
    if name == 'L9':
        return t**3, t**5 + t**4
    if name == 'T34':  # control: y^3 = x^4, torus knot T(3,4)
        return t**3, t**4
    if name == 'T35':  # control: T(3,5)
        return t**3, t**5
    r = [sp.Rational(v.numerator, v.denominator) if isinstance(v, Fr) else sp.Integer(v)
         for v in CASES[name]]
    s = sp.symbols('s')
    q = sp.Poly(sp.expand(sp.prod([s - v for v in r])), s)
    co = q.all_coeffs()[::-1]  # co[k] = coeff of s^k
    assert co[2] == -3, co
    a = co[3]; b = -co[1] - 6 * a; c = -co[0] - 9
    return t**3 - 3 * t, t**5 + a * t**4 + b * t**2 + c * t


def project(X, Y, proj):
    if proj == 'x':
        return X, Y
    if proj == 'h1':
        return sp.expand(X + 2 * Y), sp.expand(Y - 3 * X)
    if proj == 'h2':
        return sp.expand(X - 4 * Y), sp.expand(Y + 5 * X)
    raise ValueError(proj)


def disc_points(X, Y):
    """x-values over which two fibre points collide (exact polynomial, numeric roots)."""
    f = sp.resultant(X - x, Y - y, t)
    fy = sp.Poly(f, y)
    D = sp.Poly(sp.discriminant(fy.as_expr(), y), x)
    D = sp.Poly(sp.sqf_part(D.as_expr()), x)
    co = [complex(c) for c in D.all_coeffs()]
    rts = np.roots(co)
    # polish with mpmath on the exact polynomial
    import mpmath as mp
    mp.mp.dps = 40
    cof = [mp.mpf(sp.Rational(c).p) / mp.mpf(sp.Rational(c).q) for c in D.all_coeffs()]
    pol = []
    for r in rts:
        z = mp.mpc(r)
        for _ in range(60):
            z = z - mp.polyval(cof, z) / mp.polyval([cof[i] * (len(cof) - 1 - i)
                                                        for i in range(len(cof) - 1)], z)
        pol.append(complex(z))
    return f, D, pol


ROT = cmath.exp(0.1234j)  # generic real-part direction for ordering fibre points


def track(Xc, Yc, path, t_start, nmin=400):
    """Follow the t-roots of Xp(t)=path(s) for s in [0,1]; return braid letters, end roots."""
    deg = len(Xc) - 1
    cur = np.array(t_start, dtype=complex)
    s, h = 0.0, 1.0 / nmin
    letters = []
    yv = lambda tr: np.polyval(Yc, tr) * ROT
    while s < 1.0 - 1e-15:
        h = min(h, 1.0 - s)
        co = Xc.copy(); co[-1] -= path(s + h)
        new = np.roots(co)
        cost = np.abs(new[:, None] - cur[None, :])
        ri, ci = linear_sum_assignment(cost.T)
        new = new[ci]
        dt = np.max(np.abs(new - cur))
        sept = min(abs(a - b) for a, b in itertools.combinations(cur, 2))
        y0, y1 = yv(cur), yv(new)
        # scale-invariant: every pairwise difference moves < 20% of its modulus
        rel = max(abs((y1[a] - y1[b]) - (y0[a] - y0[b])) / abs(y0[a] - y0[b])
                  for a, b in itertools.combinations(range(deg), 2))
        o0, o1 = np.argsort(y0.real, kind='stable'), np.argsort(y1.real, kind='stable')
        pos0 = np.empty(deg, int); pos0[o0] = np.arange(deg)
        pos1 = np.empty(deg, int); pos1[o1] = np.arange(deg)
        nsw = sum(1 for i, j in itertools.combinations(range(deg), 2)
                  if (pos0[i] < pos0[j]) != (pos1[i] < pos1[j]))
        if (dt > 0.2 * sept or rel > 0.2 or nsw > 1) and h > 1e-13:
            h /= 2; continue
        if h <= 1e-13:
            raise RuntimeError('step underflow at s=%g' % s)
        if nsw == 1:
            (i, j), = [(i, j) for i, j in itertools.combinations(range(deg), 2)
                       if (pos0[i] < pos0[j]) != (pos1[i] < pos1[j])]
            if pos0[i] > pos0[j]:
                i, j = j, i  # i is left before the step
            k = pos0[i]
            assert pos0[j] == k + 1
            # crossing time on the linear interpolation
            a0, a1 = (y0[i] - y0[j]).real, (y1[i] - y1[j]).real
            lam = a0 / (a0 - a1)
            dim = ((1 - lam) * y0[i] + lam * y1[i] - (1 - lam) * y0[j] - lam * y1[j]).imag
            letters.append((k + 1) if dim > 0 else -(k + 1))
        cur = new; s += h; h *= 1.5
    return letters, cur


def reduce_word(w):
    out = []
    for l in w:
        if out and out[-1] == -l:
            out.pop()
        else:
            out.append(l)
    return out


def act(word, letter, n):
    """Right Artin action of sigma_letter on a free-group word (letters +-gen, 1-based)."""
    i = abs(letter)
    if letter > 0:
        img = {i: [i, i + 1, -i], i + 1: [i]}
    else:
        img = {i: [i + 1], i + 1: [-(i + 1), i, i + 1]}
    out = []
    for g in word:
        a = abs(g)
        im = img.get(a, [a])
        out.extend(im if g > 0 else [-z for z in reversed(im)])
    return reduce_word(out)


def zvk(name, proj):
    X, Y = project(*curve(name), proj)
    f, D, dpts = disc_points(X, Y)
    Xc = np.array([complex(c) for c in sp.Poly(X, t).all_coeffs()])
    Yc = np.array([complex(c) for c in sp.Poly(Y, t).all_coeffs()])
    n = len(Xc) - 1
    dp = np.array(dpts)
    spread = max(1.0, np.max(np.abs(dp - dp.mean())))
    x0 = dp.mean().real + 0.0731 * spread - 1j * (abs(dp.imag).max() + 2.3 * spread)
    co = Xc.copy(); co[-1] -= x0
    t0 = np.roots(co)
    t0 = t0[np.argsort((np.polyval(Yc, t0) * ROT).real)]
    rels, info = [], []
    for k, d in enumerate(dp):
        others = np.delete(dp, k)
        r = 0.25 * min(np.min(np.abs(others - d)) if len(others) else 1.0, 2.0)
        u = (d - x0) / abs(d - x0)
        p1 = d - r * u
        # segment must stay away from the other discriminant points
        for o in others:
            lam = max(0.0, min(1.0, ((o - x0) * np.conj(p1 - x0)).real / abs(p1 - x0) ** 2))
            assert abs(x0 + lam * (p1 - x0) - o) > 0.1 * r, ('segment too close', k)
        seg = lambda s: x0 + s * (p1 - x0)
        circ = lambda s: d - r * u * cmath.exp(2j * math.pi * s)
        back = lambda s: p1 + s * (x0 - p1)
        w1, e1 = track(Xc, Yc, seg, t0)
        w2, e2 = track(Xc, Yc, circ, e1)
        w3, e3 = track(Xc, Yc, back, e2)
        br = reduce_word(w1 + w2 + w3)
        info.append((d, br))
        for j in range(1, n + 1):
            wd = [j]
            for l in br:
                wd = act(wd, l, n)
            rel = reduce_word(wd + [-j])
            if rel:
                rels.append(rel)
    return n, rels, info, D


def gapword(w):
    return '*'.join('g[%d]%s' % (abs(l), '' if l > 0 else '^-1') for l in w) or 'One(F)'


if __name__ == '__main__':
    name, proj = sys.argv[1], sys.argv[2]
    n, rels, info, D = zvk(name, proj)
    print('# %s %s: deg %d, #disc pts %d, disc deg %d' % (name, proj, n, len(info), D.degree()))
    for d, br in info:
        print('#  x=%.6f%+.6fi  braid %s' % (d.real, d.imag, br))
    print('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;' % n)
    print('G:=F/[%s];;' % ',\n '.join(gapword(r) for r in rels))
