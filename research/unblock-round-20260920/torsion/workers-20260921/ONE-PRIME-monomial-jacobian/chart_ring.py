#!/usr/bin/env python3
"""Exact chart ring O(Y(q,n,beta)) of the one-missing-prime normal form.

theta(c,u) = (x,y) = (u^{-q}, u^n (c - beta(1/u))),  beta(w) = sum_k b_k w^k.

A polynomial g(x,y) is regular on Y iff g(theta(c,u)) has no negative
u-powers (W14 (A.2.1)).  Everything is exact over Q (fractions).

Provides
  chart_image(poly_dict, q, n, beta)  -> Laurent dict {(s,t): coeff}, s = c-exp, t = u-exp
  regular_subspace(q, n, beta, Dx, Dy) -> basis of O(Y) cap C[x,y]_{deg_x<=Dx, deg_y<=Dy}
  jac_xy, jac_cu                        -> exact Jacobians
No file outside this directory is touched.
"""
from fractions import Fraction
from math import comb
import sys

# ---------- polynomial dictionaries: {(i,j): Fraction} for x^i y^j -------------

def padd(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0:
            del r[k]
    return r

def pmul(a, b):
    r = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}

def ppow(a, e):
    r = {(0, 0): Fraction(1)}
    for _ in range(e):
        r = pmul(r, a)
    return r

def pscale(a, s):
    return {k: v * s for k, v in a.items() if v * s != 0}

def pdiff(a, var):
    r = {}
    for (i, j), v in a.items():
        if var == 0 and i != 0:  # Laurent exponents allowed
            r[(i - 1, j)] = r.get((i - 1, j), 0) + i * v
        if var == 1 and j != 0:
            r[(i, j - 1)] = r.get((i, j - 1), 0) + j * v
    return {k: v for k, v in r.items() if v != 0}

def jac(a, b):
    """a_1 b_2 - a_2 b_1 with respect to the two dictionary variables."""
    return padd(pmul(pdiff(a, 0), pdiff(b, 1)), pmul(pdiff(a, 1), pdiff(b, 0)), -1)

# ---------- the chart substitution --------------------------------------------

def beta_dict(beta, n):
    """y/u^n = c - beta(1/u) as a dict in (c,u): {(s,t)}; beta = {k: b_k}."""
    d = {(1, 0): Fraction(1)}
    for k, bk in beta.items():
        d = padd(d, {(0, -k): Fraction(bk)}, -1)
    return d

def chart_image(P, q, n, beta, cache=None):
    """Image of P (dict in x^i y^j) under theta: dict in (c-exp, u-exp)."""
    yb = beta_dict(beta, n)
    r = {}
    for (i, j), v in P.items():
        if cache is not None and j in cache:
            yj = cache[j]
        else:
            yj = ppow(yb, j)
            if cache is not None:
                cache[j] = yj
        shift = -q * i + n * j
        for (s, t), w in yj.items():
            k = (s, t + shift)
            r[k] = r.get(k, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}

def is_regular(P, q, n, beta):
    return all(t >= 0 for (s, t) in chart_image(P, q, n, beta))

# ---------- exact nullspace over Q ---------------------------------------------

def nullspace(rows, ncols):
    """rows: list of dict {col: Fraction}. Returns basis of kernel as list of
    dicts {col: Fraction} (free-variable parametrisation), exact."""
    pivots = {}  # col -> row dict (reduced)
    for row in rows:
        r = dict(row)
        # reduce by existing pivots
        changed = True
        for pc in sorted(pivots):
            if pc in r and r[pc] != 0:
                f = r[pc]
                for k, v in pivots[pc].items():
                    r[k] = r.get(k, 0) - f * v
                r = {k: v for k, v in r.items() if v != 0}
        if not r:
            continue
        pc = min(r)
        f = r[pc]
        r = {k: v / f for k, v in r.items()}
        # eliminate pc from the other pivot rows
        for pc2 in list(pivots):
            if pc in pivots[pc2]:
                g = pivots[pc2][pc]
                nr = dict(pivots[pc2])
                for k, v in r.items():
                    nr[k] = nr.get(k, 0) - g * v
                pivots[pc2] = {k: v for k, v in nr.items() if v != 0}
        pivots[pc] = r
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = {fc: Fraction(1)}
        for pc, r in pivots.items():
            if fc in r:
                vec[pc] = -r[fc]
        basis.append(vec)
    return basis

def regular_subspace(q, n, beta, Dx, Dy, extra_filter=None):
    """Basis of {P in C[x,y]: deg_x<=Dx, deg_y<=Dy, P regular on Y(q,n,beta)}."""
    mons = [(i, j) for j in range(Dy + 1) for i in range(Dx + 1)
            if extra_filter is None or extra_filter(i, j)]
    col = {m: k for k, m in enumerate(mons)}
    cache = {}
    cons = {}  # (s,t) with t<0 -> row dict
    for m in mons:
        img = chart_image({m: Fraction(1)}, q, n, beta, cache)
        for (s, t), v in img.items():
            if t < 0:
                cons.setdefault((s, t), {})[col[m]] = v
    basis = nullspace(list(cons.values()), len(mons))
    polys = []
    for vec in basis:
        polys.append({mons[k]: v for k, v in vec.items()})
    return polys, mons

# ---------- pretty printing ---------------------------------------------------

def fmt(P, vars=("x", "y")):
    if not P:
        return "0"
    terms = []
    for (i, j), v in sorted(P.items()):
        m = ""
        if i:
            m += f"{vars[0]}^{i}" if i != 1 else vars[0]
        if j:
            m += ("*" if m else "") + (f"{vars[1]}^{j}" if j != 1 else vars[1])
        terms.append(f"({v})" + ("*" + m if m else ""))
    return " + ".join(terms)

def from_sympy(expr, x, y):
    import sympy
    p = sympy.Poly(sympy.expand(expr), x, y)
    return {(int(i), int(j)): Fraction(str(v)) for (i, j), v in p.terms()}

if __name__ == "__main__":
    # quick self-test: W14 A.3 identity dx^dy = -q u^{e-1} du^dc (e = n-q)
    for q, n in [(1, 2), (1, 4), (2, 5), (3, 7)]:
        beta = {1: 1, 2: -3}
        X = chart_image({(1, 0): Fraction(1)}, q, n, beta)
        Y = chart_image({(0, 1): Fraction(1)}, q, n, beta)
        J = jac(X, Y)  # d/dc, d/du order: X_c Y_u - X_u Y_c
        print("q,n=", q, n, " Jac_(c,u)(x,y) =", fmt(J, ("c", "u")))
