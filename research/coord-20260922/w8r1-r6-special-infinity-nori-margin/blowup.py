"""Explicit point-blowup of one parametrized plane branch (truncated power
series in sigma, coefficients mod a prime), together with the boundary
components through the current point, which are always coordinate axes of
the chart.  Independent of the Euclid/characteristic-sequence formula: it
only uses orders of series and the chart rules of a point blowup.
Stopping rule (C/06 s.1): strict transform smooth and meeting the boundary
transversally at a smooth point of the boundary (no crossing point)."""
import numpy as np
P = 1000003

def order(a):
    nz = np.nonzero(a)[0]
    return int(nz[0]) if len(nz) else None

def inv(a, n):
    """Newton iteration b <- b(2 - a b) mod (P, sigma^k)."""
    b = np.array([pow(int(a[0]), P - 2, P)], dtype=np.int64); k = 1
    while k < n:
        k = min(2 * k, n)
        ab = np.convolve(a[:k] % P, b)[:k] % P
        t = (-ab) % P; t[0] = (t[0] + 2) % P
        b = np.convolve(b, t)[:k] % P
    return b

def powinv(a, q, n):
    """a^(-q) truncated to n terms (repeated squaring)."""
    base = inv(a, n); res = np.zeros(n, dtype=np.int64); res[0] = 1
    while q:
        if q & 1: res = mul(res, base, n)
        q >>= 1
        if q: base = mul(base, base, n)
    return res

def mul(a, b, n):
    c = np.convolve(a[:n] % P, b[:n] % P)[:n] % P
    return c

def blowup(x, y, bx, by, maxsteps=100000):
    """x,y: int64 arrays (series in sigma), x(0)=y(0)=0; bx/by: whether the
    axis {x=0}/{y=0} is a boundary component.  Returns multiplicity list."""
    mults = []
    for _ in range(maxsteps):
        ox, oy = order(x), order(y)
        if ox is None and oy is None:
            raise RuntimeError("precision exhausted")
        ox = 10**9 if ox is None else ox; oy = 10**9 if oy is None else oy
        # stopping test
        if not (bx and by):
            if bx and ox == 1: return mults
            if by and oy == 1: return mults
            if not bx and not by and min(ox, oy) == 1 and mults: return mults
            if not bx and not by and min(ox, oy) == 1 and not mults: return mults
        m = min(ox, oy); mults.append(m)
        if ox <= oy:
            n = min(len(x), len(y)) - m
            X0, Y0 = x[m:m + n], y[m:m + n]
            y1 = mul(Y0, inv(X0, n), n)
            x = x[:n + m] if False else x[:len(x)]
            x = x[:m + n]
            if oy == ox:   # new point off both old axes: translate
                y1 = y1.copy(); y1[0] = 0
                bx, by = True, False
            else:
                bx, by = True, by
            y = y1
            x = x[:len(y1)] if len(x) > len(y1) else x
        else:
            n = min(len(x), len(y)) - m
            X0, Y0 = x[m:m + n], y[m:m + n]
            x1 = mul(X0, inv(Y0, n), n)
            bx, by = bx, True
            x = x1
            y = y[:len(x1)]
    raise RuntimeError("no termination")

def series_from_exps(terms, N):
    a = np.zeros(N, dtype=np.int64)
    for e, c in terms:
        if e < N: a[e] = (a[e] + c) % P
    return a

def blowup_fast(x, y, bx, by, maxsteps=10**6):
    """Same chart rules as blowup(); a run of q consecutive blowups in the
    same chart (y <- y/x repeated, orders forced) is done as y*x^(-q)."""
    mults = []
    for _ in range(maxsteps):
        ox, oy = order(x), order(y)
        if ox is None and oy is None:
            raise RuntimeError("precision exhausted")
        # an identically zero coordinate (exact monomial input) has order oo
        ox = 10**9 if ox is None else ox; oy = 10**9 if oy is None else oy
        if not (bx and by):
            if bx and ox == 1: return mults
            if by and oy == 1: return mults
            if not bx and not by and min(ox, oy) == 1: return mults
        if min(ox, oy) >= 10**9 // 2: raise RuntimeError("precision exhausted")
        if ox > oy:   # symmetric: swap roles
            x, y, bx, by = y, x, by, bx
            ox, oy = oy, ox
        m = ox
        # number of forced steps with oy - j*ox > ox (no translation, and after
        # the first step bx=True with ox>=2 so no stop); at least 1 step
        q = max(1, (oy - 1) // ox - 1) if ox >= 2 else 1
        q = min(q, max(1, (oy - ox) // ox)) if oy > ox else 1
        n = min(len(x), len(y)) - q * m
        X0, Y0 = x[m:m + n], y[q * m:q * m + n]
        y1 = mul(Y0, powinv(X0, q, n), n)
        mults += [m] * q
        if oy == ox:
            y1 = y1.copy(); y1[0] = 0; bx, by = True, False
        else:
            bx = True
        x, y = x[:n], y1
    raise RuntimeError("no termination")
