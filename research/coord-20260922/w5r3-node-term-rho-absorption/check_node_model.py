#!/usr/bin/env python3
"""Abstract permutation models on the neighbourhood group NG of N(C)\\C for
class (I) with N=1 node and k A_2 cusps.

NG = ( *_{<m>} K_w ) * <l> / << [m, l m l^-1] >>,   K_w = <m, m2_w | m m2 m = m2 m m2>.
A model is (M, {M2_w}, L) in S_mu.  We check every local Keller count, (4.2),
the Orevkov budget (B), the Euler count of X = C^2 u Z, Z_i = A^1, the H_1
compatibility with G^ab = Z, transitivity of rho(NG) and intransitivity of
rho(H_T).  Orbits/transitivity/derived subgroup are computed twice: own BFS
closure and sympy PermutationGroup (independent oracle).
Usage: python3 check_node_model.py   (exhaustive small search, < 2 min)
"""
import itertools, sys
from sympy.combinatorics import Permutation, PermutationGroup

def comp(p, q):            # p o q : apply q first
    return tuple(p[i] for i in q)
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pw(p, n):
    r = tuple(range(len(p)))
    b = p if n >= 0 else inv(p)
    for _ in range(abs(n)): r = comp(b, r)
    return r
def fix(p): return {i for i in range(len(p)) if p[i] == i}
def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(tuple(c))
    return out
def orbits(gens, pts):     # own BFS
    pts, out = set(pts), []
    while pts:
        s = pts.pop(); orb = {s}; st = [s]
        while st:
            x = st.pop()
            for g in gens:
                for y in (g[x], inv(g)[x]):
                    if y not in orb: orb.add(y); st.append(y)
        pts -= orb; out.append(frozenset(orb))
    return out

def check(mu, e, d, M, M2s, L, verbose=False):
    k, N = len(M2s), 1
    I = tuple(range(mu)); R = fix(M); Rc = set(range(mu)) - R
    res = {}
    res['M_type'] = sorted(len(c) for c in cycles(M) if len(c) > 1) == [e]*((mu-d)//e) and len(R) == d
    ok_cusp, n_w, E, orbw = True, [], 0, []
    lam = []
    for M2 in M2s:
        ok_cusp &= comp(comp(M, M2), M) == comp(comp(M2, M), M2)       # trefoil relation
        ok_cusp &= sorted(map(len, cycles(M2))) == sorted(map(len, cycles(M)))
        O = orbits([M, M2], range(mu)); orbw.append(len(O))
        lm = comp(pw(comp(M, M2), 3), pw(M, -6)); lam.append(lm)   # trefoil longitude
        ok_cusp &= comp(lm, M) == comp(M, lm)
        for o in O:
            if o <= R: ok_cusp &= len(o) == 1; continue
            Mo = {i: M[i] for i in o}; M2o = {i: M2[i] for i in o}
            ok_cusp &= any(Mo[M2o[i]] != M2o[Mo[i]] for i in o)          # Thm L: singular branch => nonabelian
            per = orbits([M, lm], o - R)                                   # Z unibranch at x
            ok_cusp &= len(per) == 1
            E += len(o) - e
        n_w.append(len(fix(M) & fix(M2)))
    res['cusp_local'] = ok_cusp
    res['eq42'] = sum(n_w) == (k-1)*d + 1
    Mp = comp(comp(L, M), inv(L)); Mq = comp(comp(inv(L), M), L)
    res['node'] = (comp(M, Mp) == comp(Mp, M) and len(fix(Mp) & R) == 2*d - mu
                   and set(i for i in range(mu) if Mp[i] != i) <= R
                   and set(i for i in range(mu) if Mq[i] != i) <= R)
    # Z covering over C^o: lambda_w act on the set of M-cycles; b^+-,node act trivially on R^c
    cyc = [frozenset(c) for c in cycles(M) if len(c) > 1]
    act = [tuple(cyc.index(frozenset(lm[i] for i in c)) for c in cyc) for lm in lam]
    comps = orbits(act, range(len(cyc))) if cyc else []
    zok = True
    for Zi in comps:
        r = len(Zi)
        chi = r*(1 - k - 2*N) + 2*N*r + sum(len(orbits([a], Zi)) for a in act)
        zok &= chi == 1
    res['Z_iso_A1'] = zok; s = len(comps)
    res['budget_B'] = mu - 1 == e*s + E
    orb_node = len(orbits([M, Mp], range(mu)))
    res['chi_X'] = 1 + s == mu*N + (1 - 2*N - k)*(d + len(cyc)) + sum(orbw) + orb_node
    res['chi_src'] = 1 == mu*N + d*(1 - 2*N - k) + N*(2*d - mu) + sum(n_w)
    gens = [M] + list(M2s) + [L]
    res['NG_transitive'] = len(orbits(gens, range(mu))) == 1
    HT = orbits([M] + list(M2s), range(mu))
    res['HT_intransitive'] = len(HT) > 1
    # independent oracle: sympy
    G = PermutationGroup([Permutation(list(g)) for g in gens])
    Gp = G.derived_subgroup()
    res['sympy_NG_transitive'] = G.is_transitive()
    res['sympy_HT_intransitive'] = not PermutationGroup([Permutation(list(g)) for g in [M]+list(M2s)]).is_transitive()
    # H_1: G^ab = Z via f_*, f_*(l) = 0  =>  rho(l) in [H,H]
    res['H1_compatible'] = Gp.contains(Permutation(list(L)))
    res['derived_transitive'] = Gp.is_transitive()
    info = dict(n_w=n_w, s=s, E=E, order=G.order(), common_fixed=sorted(set.intersection(*[fix(g) for g in [M]+list(M2s)])))
    return res, info

def search(k, mu, e, d, want=1):
    M = list(range(mu)); rest = list(range(d, mu))
    for j in range(0, len(rest), e):
        c = rest[j:j+e]
        for a in range(e): M[c[a]] = c[(a+1) % e]
    M = tuple(M); R = fix(M)
    conj = {comp(comp(g, M), inv(g)) for g in itertools.permutations(range(mu))}
    cusp_opts = []
    for M2 in conj:                      # single-cusp local admissibility
        if M2 == M: continue
        r, _ = check_cusp_only(mu, e, M, M2)
        if r: cusp_opts.append(M2)
    Ls = []
    for L in itertools.permutations(range(mu)):
        Mp = comp(comp(L, M), inv(L)); Mq = comp(comp(inv(L), M), L)
        if comp(M, Mp) == comp(Mp, M) and len(fix(Mp) & R) == 2*d - mu and \
           all(Mp[i] == i for i in range(mu) if i not in R) and all(Mq[i] == i for i in range(mu) if i not in R):
            Ls.append(L)
    found = []
    for M2s in itertools.combinations_with_replacement(cusp_opts, k):
        if sum(len(fix(M) & fix(x)) for x in M2s) != (k-1)*d + 1: continue
        for L in Ls:
            if len(orbits([M]+list(M2s)+[L], range(mu))) != 1: continue
            res, info = check(mu, e, d, M, M2s, L)
            if all(res.values()):
                found.append((M, M2s, L, info))
                if len(found) >= want: return found, len(cusp_opts), len(Ls)
    return found, len(cusp_opts), len(Ls)

def check_cusp_only(mu, e, M, M2):
    if comp(comp(M, M2), M) != comp(comp(M2, M), M2): return False, None
    R = fix(M); lm = comp(pw(comp(M, M2), 3), pw(M, -6))
    for o in orbits([M, M2], range(mu)):
        if o <= R: continue
        if all(M[M2[i]] == M2[M[i]] for i in o): return False, None
        if len(orbits([M, lm], o - R)) != 1: return False, None
    return True, None

def one(p): return '(' + ' '.join(str(x+1) for x in p) + ')'   # 1-based image list

if __name__ == '__main__':
    cases = [(1, 4, 2, 2), (1, 5, 2, 3), (1, 6, 2, 4), (1, 6, 3, 3), (2, 6, 2, 4), (2, 7, 2, 5), (2, 7, 3, 4), (3, 7, 2, 5)]
    for (k, mu, e, d) in cases:
        found, nc, nl = search(k, mu, e, d)
        print(f"k={k} mu={mu} e={e} d={d}: cusp-local options={nc} node L options={nl} models={'YES' if found else 'none'}")
        for (M, M2s, L, info) in found:
            res, _ = check(mu, e, d, M, M2s, L)
            print("  M=", one(M), " M2=", [one(x) for x in M2s], " L=", one(L))
            print("  ", {a: b for a, b in res.items()}, info)
