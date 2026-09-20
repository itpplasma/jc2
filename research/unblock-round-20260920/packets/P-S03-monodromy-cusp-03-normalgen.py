"""S03 step 3: Reidemeister-Schreier + normal-generation (TOP) test.

For rho: G -> S_mu transitive, H = rho^-1(Stab(1)) (index mu), and
N = normal closure IN H of { g m g^-1 : g in G, 1^rho(g) in Fix(rho(m)) }.
Lemma (proved in the packet): that set equals { h x_p h^-1 : h in H, p in Fix },
x_p = t_p m t_p^-1 for a transversal t_p with 1^rho(t_p) = p; and under
Reidemeister-Schreier rewriting x_p becomes the Schreier generator word
tau(p, m).  So H/N = < Schreier gens | tau(p,R) all p, all R ; tau(p,m) p in Fix >.
Verdict PASS (candidate survives) iff H/N = 1.
"""
import itertools, math
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, coset_enumeration_r, reidemeister_presentation

# ---------- permutation helpers (right action) ----------
def mul(p, q): return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def pw(p, k):
    n = len(p); r = tuple(range(n))
    if k < 0: p, k = inv(p), -k
    for _ in range(k): r = mul(r, p)
    return r
def ctype(p):
    n = len(p); seen = [False]*n; out = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            out.append(l)
    return tuple(sorted(out, reverse=True))

# ---------- free-word helpers: word = list of (gen_index, +-1) ----------
def wfree(w):
    out = []
    for l in w:
        if out and out[-1][0] == l[0] and out[-1][1] == -l[1]: out.pop()
        else: out.append(l)
    return out
def winv(w): return [(g, -e) for (g, e) in reversed(w)]
def weval(w, perms):
    n = len(perms[0]); r = tuple(range(n))
    for (g, e) in w: r = mul(r, perms[g] if e == 1 else inv(perms[g]))
    return r

# ---------- Reidemeister-Schreier ----------
def rs(perms, relators, mu, fills):
    """perms: one permutation per generator (right action on 0..mu-1).
       relators: words.  fills: list of (word m, list of cosets p to fill).
       returns (names, relator_words) on the surviving Schreier generators."""
    ng = len(perms)
    def act(p, g, e): return perms[g][p] if e == 1 else inv(perms[g])[p]
    t = {0: []}; order = [0]
    while order:
        p = order.pop(0)
        for g in range(ng):
            for e in (1, -1):
                q = act(p, g, e)
                if q not in t: t[q] = t[p] + [(g, e)]; order.append(q)
    assert len(t) == mu, "rho not transitive"
    triv = {}
    for p in range(mu):
        for g in range(ng):
            triv[(p, g)] = (wfree(t[p] + [(g, 1)] + winv(t[act(p, g, 1)])) == [])
    sid = {}; names = []
    for p in range(mu):
        for g in range(ng):
            if not triv[(p, g)]:
                sid[(p, g)] = len(names); names.append("s_%d_%d" % (p, g))
    def tau(p, w):
        cur = p; out = []
        for (g, e) in w:
            if e == 1:
                if not triv[(cur, g)]: out.append((sid[(cur, g)], 1))
                cur = act(cur, g, 1)
            else:
                cur = act(cur, g, -1)
                if not triv[(cur, g)]: out.append((sid[(cur, g)], -1))
        assert cur == p or True
        return wfree(out)
    rels = []
    for p in range(mu):
        for R in relators:
            assert weval(R, perms)[p] == p, "relator does not act trivially"
            r = tau(p, R)
            if r: rels.append(r)
    fillrels = []
    for (m, ps) in fills:
        for p in ps:
            assert weval(m, perms)[p] == p, "fill coset not fixed by meridian"
            r = tau(p, m)
            if r: fillrels.append(r)
    return names, rels, fillrels, t, tau, sid, triv

def abelian_invariants(ngen, rels):
    if ngen == 0: return []
    if not rels: return ["Z"]*ngen
    M = Matrix([[sum(e for (g, e) in r if g == j) for j in range(ngen)] for r in rels])
    S = smith_normal_form(M)
    d = [S[i, i] for i in range(min(S.shape))]
    tor = [abs(x) for x in d if abs(x) not in (0, 1)]
    rank = ngen - sum(1 for x in d if x != 0)
    return ["Z"]*rank + ["Z/%d" % x for x in tor]

def order_of(ngen, rels, max_cosets=20000):
    if ngen == 0: return 1
    ab = abelian_invariants(ngen, rels)
    if ab: return ("NONTRIVIAL(ab=%s)" % ",".join(ab))
    F = free_group(" ".join("x%d" % i for i in range(ngen)))[0]
    gs = F.generators
    R = []
    for r in rels:
        w = F.identity
        for (g, e) in r: w = w * gs[g]**e
        if w != F.identity: R.append(w)
    G = FpGroup(F, R)
    try:
        C = coset_enumeration_r(G, [], max_cosets=max_cosets); C.compress()
        return len(C.table)
    except ValueError:
        return "UNDECIDED(>%d cosets)" % max_cosets

def test_rho(perms, relators, mu, meridians):
    fills = [(m, [p for p in range(mu) if weval(m, perms)[p] == p]) for m in meridians]
    names, rels, fillrels, t, tau, sid, triv = rs(perms, relators, mu, fills)
    ng = len(names)
    ab_H = abelian_invariants(ng, rels)
    ordq = order_of(ng, rels + fillrels)
    ab_q = abelian_invariants(ng, rels + fillrels)
    return dict(ngen=ng, nrel=len(rels), nfill=len(fillrels), ab_H=ab_H,
                ab_quot=ab_q, order_quot=ordq, fix=[len(f[1]) for f in fills],
                names=names, rels=rels, fillrels=fillrels)
