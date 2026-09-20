"""Core: Reidemeister-Schreier + Fox Jacobian + Smith normal form over Z.

Convention: permutations are tuples p with p[i] = image of i.
Composition is RIGHT-ACTION order:  mult(p,q)[i] = q[p[i]]  ("apply p then q").
With this convention rho: G -> Sym(mu) is a homomorphism for the right action
i . g = rho(g)[i], and H = rho^{-1}(Stab(0)) is the subgroup of index mu.
A word is a list of (generator_index, exponent) with exponent in {+1,-1}.
"""
from itertools import permutations as _perms
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def ident(mu):
    return tuple(range(mu))


def mult(p, q):
    return tuple(q[p[i]] for i in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def word_value(w, gens, mu):
    v = ident(mu)
    for g, e in w:
        v = mult(v, gens[g] if e > 0 else inv(gens[g]))
    return v


def cycle_type(p):
    mu = len(p)
    seen = [False] * mu
    ct = []
    for i in range(mu):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))


def n_fixed(p):
    return sum(1 for i, j in enumerate(p) if i == j)


def n_moved(p):
    return len(p) - n_fixed(p)


def is_transitive(gens, mu):
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for g in gens:
            for v in (g[u], inv(g)[u]):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return len(seen) == mu


def schreier_tree(gens, mu):
    """Returns the set of trivial Schreier generators (u, g) (spanning-tree edges)."""
    visited = {0}
    tree = set()
    queue = [0]
    invs = [inv(g) for g in gens]
    while queue:
        u = queue.pop(0)
        for gi, g in enumerate(gens):
            w = g[u]
            if w not in visited:
                visited.add(w)
                tree.add((u, gi))          # t_u * x = t_w
                queue.append(w)
            v = invs[gi][u]
            if v not in visited:
                visited.add(v)
                tree.add((v, gi))          # t_v * x = t_u
                queue.append(v)
    assert len(visited) == mu, "not transitive"
    assert len(tree) == mu - 1
    return tree


def rs_relation_matrix(gens, relators, mu):
    """Rows = rewritten relators t r t^{-1}; columns = nontrivial Schreier gens."""
    tree = schreier_tree(gens, mu)
    cols = [(u, gi) for u in range(mu) for gi in range(len(gens)) if (u, gi) not in tree]
    colidx = {c: k for k, c in enumerate(cols)}
    invs = [inv(g) for g in gens]
    rows = []
    for t in range(mu):
        for r in relators:
            row = [0] * len(cols)
            u = t
            for gi, e in r:
                if e > 0:
                    if (u, gi) in colidx:
                        row[colidx[(u, gi)]] += 1
                    u = gens[gi][u]
                else:
                    v = invs[gi][u]
                    if (v, gi) in colidx:
                        row[colidx[(v, gi)]] -= 1
                    u = v
            assert u == t, "relator does not close up: rho is not a homomorphism"
            rows.append(row)
    return rows, len(cols)


def abelianization(gens, relators, mu):
    """H_1(H;Z) as (free_rank, sorted list of torsion invariant factors > 1)."""
    rows, ncols = rs_relation_matrix(gens, relators, mu)
    if ncols == 0:
        return 0, []
    rows = [r for r in rows if any(r)]
    if not rows:
        return ncols, []
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.rows, S.cols))]
    diag = [d for d in diag if d != 0]
    tors = sorted(d for d in diag if d > 1)
    return ncols - len(diag), tors


def all_perms(mu):
    return list(_perms(range(mu)))


def centralizer(p, pool):
    return [q for q in pool if mult(p, q) == mult(q, p)]


def cycle_type_reps(mu):
    """One representative permutation per cycle type of S_mu."""
    reps = {}
    for p in all_perms(mu):
        ct = cycle_type(p)
        if ct not in reps:
            reps[ct] = p
    return reps
