#!/usr/bin/env python3
"""NN d-invariant of a plane curve with one place at infinity, by explicit
blow-ups of the branch at infinity together with the boundary.

d := -K_X.Cbar - 1 = 3n - 1 - sum_P m_P, X = minimal blow-up of P^2 in which
the strict transform of the branch at infinity is smooth, transverse to the
total boundary D and meets it at a smooth point of D (minimal SNC resolution
of branch + line at infinity).  n = projective degree.
Series arithmetic: exact rationals, truncated power series in s = 1/t.
"""
from fractions import Fraction as Fr
import sys

T = 300  # truncation order


def ordr(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return None


def mul(a, b):
    n = min(len(a), len(b))
    r = [Fr(0)] * n
    for i, x in enumerate(a[:n]):
        if x == 0:
            continue
        for j in range(n - i):
            if b[j] != 0:
                r[i + j] += x * b[j]
    return r


def inv(a):  # a[0] != 0
    n = len(a)
    r = [Fr(0)] * n
    r[0] = 1 / a[0]
    for k in range(1, n):
        s = Fr(0)
        for j in range(1, k + 1):
            if a[j] != 0:
                s += a[j] * r[k - j]
        r[k] = -s / a[0]
    return r


def div(y, x):
    """y/x where ord y >= ord x = k: shift both by k then multiply."""
    k = ordr(x)
    xs, ys = x[k:], y[k:]
    n = min(len(xs), len(ys))
    return mul(ys[:n], inv(xs[:n]))


def resolve(X, Z, verbose=False):
    """Branch (X(s), Z(s)) at origin, boundary {Z=0} through it.
    Returns list of multiplicities of blown-up points."""
    x, y = X, Z
    comps = {'y'}  # boundary components through current point, as axes
    mults = []
    while True:
        ox, oy = ordr(x), ordr(y)
        INF = 10**9
        if ox is None:
            assert 'x' not in comps, "branch on boundary / precision"
            ox = INF
        if oy is None:
            assert 'y' not in comps, "branch on boundary / precision"
            oy = INF
        assert min(ox, oy) < INF
        assert ox > 0 and oy > 0
        m = min(ox, oy)
        # stopping test: smooth, on exactly one component, transverse
        if m == 1 and len(comps) == 1:
            c = next(iter(comps))
            if (c == 'y' and oy == 1) or (c == 'x' and ox == 1):
                break
        mults.append(m)
        if len(x) < 40:
            raise RuntimeError("precision too low")
        if oy >= ox:
            # chart (x, y1 = y/x); E = {x=0}; old {y=0} -> {y1=0}
            y1 = div(y, x)
            new = {'x'}
            if y1[0] == 0:
                if 'y' in comps:
                    new.add('y')
            else:
                y1 = [y1[0] * 0] + y1[1:]
            x, y, comps = x[:len(y1)], y1, new
        else:
            x1 = div(x, y)
            new = {'y'}
            if x1[0] == 0:
                if 'x' in comps:
                    new.add('x')
            else:
                x1 = [Fr(0)] + x1[1:]
            x, y, comps = x1, y[:len(x1)], new
        n = min(len(x), len(y))
        x, y = x[:n], y[:n]
    return mults


def laurent_to_germ(pc, qc):
    """pc, qc: dicts exponent(t)->coeff, Laurent polys in t, deg q > deg p > 0
    (after swapping).  Returns (X, Z) = (p/q, 1/q) as series in s = 1/t and n."""
    dp, dq = max(pc), max(qc)
    if dp > dq:
        pc, qc, dp, dq = qc, pc, dq, dp
    assert dq > dp

    def rev(c, d):  # t^{-d} * c(t) as series in s: coefficient of s^{d-e}
        lo = d - min(c)
        a = [Fr(0)] * max(T, lo + 1)
        for e, v in c.items():
            a[d - e] += Fr(v)
        return a[:T]
    pr, qr = rev(pc, dp), rev(qc, dq)
    iq = inv(qr)
    X = [Fr(0)] * (dq - dp) + mul(pr, iq)[:T - (dq - dp)]
    Z = [Fr(0)] * dq + iq[:T - dq]
    return X, Z, dq


def d_invariant(pc, qc):
    X, Z, n = laurent_to_germ(pc, qc)
    ms = resolve(X, Z)
    return 3 * n - 1 - sum(ms), n, ms


if __name__ == "__main__":
    # positive controls
    for name, p, q in [("line (t,0+t)", {1: 1}, {1: 1, 0: 0}),
                       ("parabola", {1: 1}, {2: 1}),
                       ("(2,3) node", {2: 1, 0: -1}, {3: 1, 1: -1}),
                       ("(3,5)", {3: 1}, {5: 1, 1: 1})]:
        if name.startswith("line"):
            continue
        d, n, ms = d_invariant(p, q)
        print(name, "n=", n, "d=", d, "mults=", ms)
