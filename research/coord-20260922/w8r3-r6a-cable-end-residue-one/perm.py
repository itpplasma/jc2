"""Minimal permutation toolkit (own code, independent of the frozen checkers).

Permutations are tuples p with p[i] = image of i.  mul(a, b) = a o b
(apply b first, then a), i.e. right-to-left composition as in
nine-sheet-control.md s.3.
"""


def ident(n):
    return tuple(range(n))


def mul(*ps):
    n = len(ps[0])
    out = list(range(n))
    for p in reversed(ps):
        out = [p[i] for i in out]
    return tuple(out)


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def pw(p, k):
    n = len(p)
    if k < 0:
        p, k = inv(p), -k
    r = ident(n)
    for _ in range(k):
        r = mul(p, r)
    return r


def cyc(n, *cycles):
    out = list(range(n))
    for c in cycles:
        for i, a in enumerate(c):
            out[a] = c[(i + 1) % len(c)]
    return tuple(out)


def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        out.append(tuple(c))
    return out


def ctype(p):
    return sorted(len(c) for c in cycles(p))


def orbits(gens, n):
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for g in gens:
        for i in range(n):
            parent[find(i)] = find(g[i])
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return sorted(groups.values())


def commutes(a, b):
    return mul(a, b) == mul(b, a)


def residue_data(m, ell):
    """Group the m-cycles and report how ell permutes them.

    Returns a list of (e, f) per <m,ell>-orbit: e = m-cycle length,
    f = length of the ell-orbit on the set of m-cycles (requires [m,ell]=1).
    """
    assert commutes(m, ell)
    cs = cycles(m)
    idx = {}
    for k, c in enumerate(cs):
        for a in c:
            idx[a] = k
    act = [idx[ell[c[0]]] for c in cs]
    seen, out = set(), []
    for k in range(len(cs)):
        if k in seen:
            continue
        f, j = 0, k
        while j not in seen:
            seen.add(j)
            f += 1
            j = act[j]
        out.append((len(cs[k]), f))
    return sorted(out)
