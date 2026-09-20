#!/usr/bin/env python3
"""Library for packet P-INV-D-construction-3.

Reidemeister-Schreier rewriting of a finite-index subgroup H = rho^{-1}(Stab 0)
of a finitely presented group G = <g_0..g_{n-1} | r_0..r_{k-1}>, abelianisation
of the RS presentation (== Fox derivative matrix of the relators evaluated in
the permutation module Z[G/H]), and Smith normal form over Z.

Conventions: permutations are 0-indexed tuples, acting on the RIGHT:
i^p = p[i].  Words are lists of (generator index, +1/-1).
"""
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

# ---------- permutations ----------
def pid(mu):
    return tuple(range(mu))

def pmul(p, q):
    "i^(p*q) = (i^p)^q"
    return tuple(q[p[i]] for i in range(len(p)))

def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def ppow(p, e):
    mu = len(p)
    if e < 0:
        p, e = pinv(p), -e
    r = pid(mu)
    for _ in range(e):
        r = pmul(r, p)
    return r

def supp(p):
    return [i for i, j in enumerate(p) if i != j]

def nfix(p):
    return sum(1 for i, j in enumerate(p) if i == j)

def cycle_type(p):
    seen = [False] * len(p)
    ct = []
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))

def wperm(word, perms):
    "permutation of a word in the given generator images"
    mu = len(perms[0])
    r = pid(mu)
    for (a, e) in word:
        r = pmul(r, perms[a] if e == 1 else pinv(perms[a]))
    return r

def is_transitive(perms, mu):
    seen = {0}
    stack = [0]
    while stack:
        c = stack.pop()
        for p in perms:
            for q in (p, pinv(p)):
                d = q[c]
                if d not in seen:
                    seen.add(d)
                    stack.append(d)
    return len(seen) == mu

# ---------- Reidemeister-Schreier ----------
def rs_data(ngens, perms):
    """Schreier tree from coset 0 and the index of non-tree generators.
    Returns (P, Pi, tree, index) where index maps (coset, gen) -> column."""
    mu = len(perms[0])
    P = [tuple(p) for p in perms]
    Pi = [pinv(p) for p in P]
    seen = {0}
    tree = set()                      # forward edges (coset, gen) used by the tree
    frontier = [0]
    while frontier:
        nf = []
        for c in frontier:
            for a in range(ngens):
                d = P[a][c]
                if d not in seen:
                    seen.add(d); tree.add((c, a)); nf.append(d)
                e = Pi[a][c]
                if e not in seen:
                    seen.add(e); tree.add((e, a)); nf.append(e)
        frontier = nf
    if len(seen) != mu:
        raise ValueError("rho is not transitive: cannot build a Schreier tree")
    assert len(tree) == mu - 1
    index = {}
    for c in range(mu):
        for a in range(ngens):
            if (c, a) not in tree:
                index[(c, a)] = len(index)
    return P, Pi, tree, index

def rewrite_abelian(word, c, P, Pi, index, ncols):
    "abelianised RS rewriting of `word` read from coset c; returns (row, end coset)"
    row = [0] * ncols
    for (a, e) in word:
        if e == 1:
            key = (c, a); c = P[a][c]; s = 1
        else:
            c = Pi[a][c]; key = (c, a); s = -1
        j = index.get(key)
        if j is not None:
            row[j] += s
    return row, c

def Hab(ngens, relators, perms, verbose=False):
    """H^{ab} for H = rho^{-1}(Stab 0).  Returns (free rank, torsion list, ncols)."""
    mu = len(perms[0])
    P, Pi, tree, index = rs_data(ngens, perms)
    ncols = len(index)
    assert ncols == ngens * mu - (mu - 1)
    rows = []
    for c in range(mu):
        for r in relators:
            row, end = rewrite_abelian(r, c, P, Pi, index, ncols)
            assert end == c, "relator does not close up: rho is not a homomorphism"
            rows.append(row)
    if not rows:
        return ncols, [], ncols
    M = Matrix(rows)
    S = smith_normal_form(M, domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols)) if S[i, i] != 0]
    free = ncols - len(diag)
    tors = [d for d in diag if d > 1]
    return free, tors, ncols

def fmt(free, tors):
    parts = []
    if free:
        parts.append("Z^%d" % free if free > 1 else "Z")
    for d in tors:
        parts.append("Z/%d" % d)
    return " + ".join(parts) if parts else "0"

# ---------- standard presentations ----------
def torus_group(a, b):
    "<u,v | u^a v^-b>; generators 0=u, 1=v"
    rel = [(0, 1)] * a + [(1, -1)] * b
    return 2, [rel]

def braid3():
    "<x,y | x y x y^-1 x^-1 y^-1>; generators 0=x, 1=y"
    return 2, [[(0, 1), (1, 1), (0, 1), (1, -1), (0, -1), (1, -1)]]

def free_group(n):
    return n, []

def abelian_free2():
    "Z^2 = <a,b | [a,b]>"
    return 2, [[(0, 1), (1, 1), (0, -1), (1, -1)]]

def meridian_word(a, b):
    "m = u^alpha v^beta with b*alpha + a*beta = 1 (torus knot meridian)"
    from sympy import gcdex
    al, be, g = gcdex(b, a)
    assert g == 1
    al, be = int(al), int(be)
    return [(0, 1)] * al if al >= 0 else [(0, -1)] * (-al), be

def meridian(a, b):
    from sympy import gcdex
    al, be, g = gcdex(b, a)
    assert int(g) == 1, (a, b)
    al, be = int(al), int(be)
    w = ([(0, 1)] * al if al >= 0 else [(0, -1)] * (-al))
    w += ([(1, 1)] * be if be >= 0 else [(1, -1)] * (-be))
    return w
