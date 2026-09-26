#!/usr/bin/env python3
"""k=1 neighbourhood-group models: ONE unibranch cusp of torus type T(p,q) plus N nodes.

Local cusp group K = <u,v | u^p = v^q>, meridian m = u^a v^b (a q + b p = 1), centre z = u^p,
longitude lambda = z m^{-pq}.  Stage 1 (local, exhaustive): all homs K -> S_n with
M = rho(m) in canonical form of type e^r 1^eps, transitive image; filters: nonabelian
(Theorem L), unibranch (<M, lambda> transitive on supp M).  Stage 2 (global): a model is
one fixed sheet (n_1 = 1, (4.2) with k=1) plus a multiset of local orbits, plus N node
letters L_j; every admissibility line (a)-(h) of w5r3 is re-checked from scratch.
Independent oracle for stage 1: oracle_gap.g (braid-closure presentation, meridian x1,
LowIndexSubgroupsFpGroup); compare the per-(knot,n,type) hom counts printed here.
Usage: python3 search_k1.py [NMAX] [MUMAX]   (defaults 8 10; each run < 120 s)
"""
import itertools, random, sys
from sympy.combinatorics import Permutation, PermutationGroup

def comp(p, q): return tuple(p[i] for i in q)          # p o q, apply q first
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pw(p, k):
    r = tuple(range(len(p))); b = p if k >= 0 else inv(p)
    for _ in range(abs(k)): r = comp(b, r)
    return r
def fix(p): return {i for i in range(len(p)) if p[i] == i}
def supp(p): return {i for i in range(len(p)) if p[i] != i}
def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = p[j]
        out.append(tuple(c))
    return out
def orbits(gens, pts):                                  # own BFS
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

KNOTS = {'A2=T(2,3)': (2, 3), 'A4=T(2,5)': (2, 5), 'A6=T(2,7)': (2, 7),
         'E6=T(3,4)': (3, 4), 'E8=T(3,5)': (3, 5)}
def ab(p, q):
    for a in (1, -1):
        if (1 - a*q) % p == 0: return a, (1 - a*q)//p
    raise ValueError

def U_from(M, V, p, q):
    a, b = ab(p, q)
    return comp(M, pw(V, -b)) if a == 1 else comp(pw(V, b), inv(M))   # m = u^a v^b

def canonM(n, e, r):
    M = list(range(n))
    for j in range(r):
        c = list(range(j*e, (j+1)*e))
        for t in range(e): M[c[t]] = c[(t+1) % e]
    return tuple(M)

def local(p, q, n, e, r):
    """all homs with rho(m) = canonM, transitive image. Returns (count_transitive, admissible list)."""
    M = canonM(n, e, r); cnt = 0; adm = []
    for V in itertools.permutations(range(n)):
        U = U_from(M, V, p, q)
        if pw(U, p) != pw(V, q): continue
        if len(orbits([U, V], range(n))) != 1: continue
        cnt += 1
        if comp(U, V) == comp(V, U): continue                      # Theorem L: nonabelian
        lam = comp(pw(U, p), pw(M, -p*q))
        if comp(lam, M) != comp(M, lam): continue                  # peripheral torus sanity
        if len(orbits([M, lam], supp(M))) != 1: continue           # unibranch Z at x
        adm.append((M, U, V))
    return cnt, adm

def check_global(p, q, e, M, U, V, Ls):
    mu, N = len(M), len(Ls); I = range(mu); R = fix(M); Rc = set(I) - R; d = len(R)
    a, b = ab(p, q); res = {}
    res['M_type'] = all(len(c) in (1, e) for c in cycles(M)) and d < mu
    res['K_relations'] = pw(U, p) == pw(V, q) and comp(pw(U, a), pw(V, b)) == M
    lam = comp(pw(U, p), pw(M, -p*q)); ok = comp(lam, M) == comp(M, lam); E = 0; zpts = 0
    OK = orbits([U, V], I)
    for o in OK:
        if o <= R: ok &= len(o) == 1; continue
        ok &= any(U[V[i]] != V[U[i]] for i in o)                       # Theorem L
        ok &= len(orbits([M, lam], o - R)) == 1                        # unibranch Z
        E += len(o) - e; zpts += 1
    res['cusp_local'] = ok
    n1 = len(R & fix(U) & fix(V))
    res['eq42'] = n1 == 1                                              # (k-1)d+1 with k=1
    nodeok, orb_node = True, 0
    for L in Ls:
        Mp = comp(comp(L, M), inv(L)); Mq = comp(comp(inv(L), M), L)
        nodeok &= comp(M, Mp) == comp(Mp, M) and len(fix(Mp) & R) == 2*d - mu
        nodeok &= supp(Mp) <= R and supp(Mq) <= R
        orb_node += len(orbits([M, Mp], I))
    res['node'] = nodeok
    cyc = [frozenset(c) for c in cycles(M) if len(c) > 1]
    act = tuple(cyc.index(frozenset(lam[i] for i in c)) for c in cyc)
    comps = orbits([act], range(len(cyc)))
    res['Z_iso_A1'] = all(len(Z)*(1-1-2*N) + 2*N*len(Z) + len(orbits([act], Z)) == 1 for Z in comps)
    s = len(comps)
    res['budget_B'] = mu - 1 == e*s + E
    res['chi_X'] = 1 + s == mu*N + (1-2*N-1)*(d+len(cyc)) + len(OK) + orb_node
    res['chi_src'] = 1 == mu*N + d*(1-2*N-1) + N*(2*d-mu) + n1
    gens = [U, V] + list(Ls)
    res['NG_transitive'] = len(orbits(gens, I)) == 1
    res['HT_intransitive'] = len(OK) > 1
    G = PermutationGroup([Permutation(list(g)) for g in gens]); Gp = G.derived_subgroup()
    res['sympy_transitive'] = G.is_transitive()
    res['sympy_HT_intransitive'] = not PermutationGroup([Permutation(list(U)), Permutation(list(V))]).is_transitive()
    res['H1_compatible'] = all(Gp.contains(Permutation(list(L))) for L in Ls)
    return res, dict(mu=mu, d=d, s=s, E=E, zpts=zpts, order=G.order())

def randL(mu, R, Rc, rng):
    R, Rc = sorted(R), sorted(Rc); L = [None]*mu
    A = rng.sample(R, len(Rc)); B = rng.sample(R, len(Rc))
    for x, y in zip(Rc, A): L[x] = y
    for x, y in zip(B, rng.sample(Rc, len(Rc))): L[x] = y
    rest_dom = [x for x in R if x not in B]; rest_cod = [y for y in R if y not in A]
    for x, y in zip(rest_dom, rng.sample(rest_cod, len(rest_cod))): L[x] = y
    return tuple(L)

def assemble(parts):
    """parts: list of (M,U,V) on disjoint blocks; sheet 0 is the common fixed sheet."""
    mu = 1 + sum(len(P[0]) for P in parts); M, U, V = [0], [0], [0]; off = 1
    for (m, u, v) in parts:
        M += [off+i for i in m]; U += [off+i for i in u]; V += [off+i for i in v]; off += len(m)
    return tuple(M), tuple(U), tuple(V)

def one(g): return '[' + ' '.join(str(x) for x in g) + ']'

if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    MUMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    rng = random.Random(20260923)
    for name, (p, q) in KNOTS.items():
        for e in (2, 3):
            cat = []
            for n in range(e+1, NMAX+1):
                for r in range(1, n//e + 1):
                    eps = n - e*r
                    cnt, adm = local(p, q, n, e, r)
                    print(f"LOCAL {name} e={e} n={n} type={e}^{r} 1^{eps} delta={e*r-eps} homs={cnt} admissible={len(adm)}")
                    if adm: cat.append((n, r, eps, e*r - eps, adm))
            # global: multisets of admissible orbit types with 1 + sum n <= MUMAX
            idx = list(range(len(cat))); surv = []
            for size in range(1, MUMAX):
                for combo in itertools.combinations_with_replacement(idx, size):
                    if 1 + sum(cat[i][0] for i in combo) > MUMAX: continue
                    delta = sum(cat[i][3] for i in combo)
                    if delta > 1: continue                              # node infeasible: mu > 2d
                    for N in (1, 2):
                        found = None
                        for t in range(300):
                            parts = [rng.choice(cat[i][4]) for i in combo]
                            M, U, V = assemble(parts); R = fix(M); Rc = set(range(len(M))) - R
                            Ls = [randL(len(M), R, Rc, rng) for _ in range(N)]
                            if len(orbits([U, V] + Ls, range(len(M)))) != 1: continue
                            res, info = check_global(p, q, e, M, U, V, Ls)
                            if all(res.values()): found = (M, U, V, Ls, info); break
                        tag = [(cat[i][0], cat[i][1], cat[i][2]) for i in combo]
                        print(f"GLOBAL {name} e={e} N={N} orbits(n,r,eps)={tag} sum_delta={delta} -> {'SURVIVOR' if found else 'none found (random, 300 tries)'}")
                        if found:
                            M, U, V, Ls, info = found
                            print(f"   {info}  M={one(M)} U={one(U)} V={one(V)} L={[one(L) for L in Ls]}")
