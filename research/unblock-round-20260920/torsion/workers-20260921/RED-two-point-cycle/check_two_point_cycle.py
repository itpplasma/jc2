#!/usr/bin/env python3
"""Two-point-cycle permutation controls (falsification phase (a) and (c)).

A datum lives in the frame of b_{y_1} with y_2 pulled back through the
C_1 tube (the frame C/300 section 3 would use for the edge C_1--y_2):

  m1, m2      : branch meridians of C_1, C_2 at y_1 (commute)
  E1, E2      : missing sets of the two branches at y_1 (disjoint)
  m2b, E2b    : C_2 meridian and missing set at y_2, pulled back by T_1
                (the C_1 data at y_2 pulled back are m1, E1 by (TUBE))
  H           : rho(h) = T_1^{-1} T_2, the cycle holonomy; must satisfy
                H m2 H^{-1} = m2b and H(E2) = E2b (C_2 tube lemma)
  r           : unselected defect reserve sum_{z in S\\T} Delta_z

Reviewed hypotheses checked (all must hold for a valid control):
  H1 node commutation [m1,m2]=[m1,m2b]=1          (local torus group)
  H2 missing sets contain meridian supports        (C/31 retained=fixed)
  H3 branch missing sets disjoint at each point    (C/126 separation)
  H4 orbitwise (L): on each local orbit at most one branch is missing and
     the other meridian acts trivially there       (C/126 (L))
  H5 tube conjugation and set transport            (C/284 tube lemma)
  H6 ledger sum e_i + sum Delta = mu-1             (C/31 / C/287 (B))
  H7 transitivity of <K_{y1}, K'_{y2}, H>          (connected source)
Output: exact identity |A1 n A2'| = 1 + r + Delta_2 - |A1 n (E2b u V2b)|.
"""
import itertools, random, sys

def compose(p, q):            # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(p)))
def inverse(p):
    q = [0]*len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
def supp(p): return frozenset(i for i in range(len(p)) if p[i] != i)
def orbits(gens, n):
    seen, out = set(), []
    for s in range(n):
        if s in seen: continue
        orb, stack = {s}, [s]
        while stack:
            x = stack.pop()
            for g in gens:
                y = g[x]
                if y not in orb: orb.add(y); stack.append(y)
        seen |= orb; out.append(frozenset(orb))
    return out
def fix(gens, n): return frozenset(i for i in range(n) if all(g[i] == i for g in gens))
def img(p, S): return frozenset(p[i] for i in S)
def cyc(p):  # cycle from tuple list
    n = max(max(c) for c in p) + 1 if p else 0
    return p

def perm_from_cycles(n, cycles):
    p = list(range(n))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]): p[a] = b
    return tuple(p)

def local_ok(m1, m2, E1, E2, n):
    """H1-H4 at one point with branch data (m1,E1),(m2,E2)."""
    if compose(m1, m2) != compose(m2, m1): return False, "H1 commutation"
    if not supp(m1) <= E1 or not supp(m2) <= E2: return False, "H2 support"
    if E1 & E2: return False, "H3 separation"
    for O in orbits([m1, m2], n):
        miss1, miss2 = bool(O & E1), bool(O & E2)
        if miss1 and miss2: return False, "H4 (L) two missing branches on one orbit"
        if miss1 and any(m2[i] != i for i in O): return False, "H4 (L) other meridian nontrivial"
        if miss2 and any(m1[i] != i for i in O): return False, "H4 (L) other meridian nontrivial"
    return True, ""

def analyse(n, m1, m2, E1, E2, m2b, E2b, H, r, verbose=True, require_transitive=True):
    E1, E2, E2b = frozenset(E1), frozenset(E2), frozenset(E2b)
    ok, why = local_ok(m1, m2, E1, E2, n)
    if not ok: return None, "y1: " + why
    ok, why = local_ok(m1, m2b, E1, E2b, n)
    if not ok: return None, "y2: " + why
    if compose(compose(H, m2), inverse(H)) != m2b: return None, "H5 tube conjugation"
    if img(H, E2) != E2b: return None, "H5 tube set transport"
    Om = frozenset(range(n))
    A1 = fix([m1, m2], n) - E1 - E2;  V1 = Om - E1 - E2 - A1
    A2 = fix([m1, m2b], n) - E1 - E2b; V2 = Om - E1 - E2b - A2
    e1, e2, D1, D2 = len(E1), len(E2), len(V1), len(V2)
    if e1 + e2 + D1 + D2 + r != n - 1: return None, "H6 ledger %d+%d+%d+%d+%d != %d" % (e1, e2, D1, D2, r, n-1)
    gens = [m1, m2, m2b, H]
    trans4 = len(orbits(gens, n)) == 1
    if require_transitive and not trans4: return None, "H7 not transitive"
    common = A1 & A2
    excess = len(A1 & (E2b | V2)) - D2
    assert len(common) == 1 + r + D2 - len(A1 & (E2b | V2))
    res = dict(mu=n, e1=e1, e2=e2, D1=D1, D2=D2, r=r, n1=len(A1), n2=len(A2),
               eps=excess, common=sorted(common), bound=1 + r,
               cyc_preserves_R2=(img(H, E2) == E2), transitive4=trans4)
    if verbose: print(res)
    return res, ""

# ---------- (a1) replay the C/300 section 5 S5 control ----------------------
def control_c300():
    n = 5
    m1 = perm_from_cycles(n, [(0, 1)]); m2 = perm_from_cycles(n, [(2, 3)])
    E1, E2 = {0, 1}, {2, 3}
    T1 = perm_from_cycles(n, [(0, 1, 2)]); T2 = perm_from_cycles(n, [(2, 3, 4)])
    # y2 data in the y2 frame: K_1 = <(23),(45)> -> zero-based (1,2),(3,4)
    m1p = perm_from_cycles(n, [(1, 2)]); m2p = perm_from_cycles(n, [(3, 4)])
    assert compose(compose(T1, m1), inverse(T1)) == m1p and img(T1, E1) == {1, 2}
    assert compose(compose(T2, m2), inverse(T2)) == m2p and img(T2, E2) == {3, 4}
    H = compose(inverse(T1), T2)
    m2b = compose(compose(inverse(T1), m2p), T1); E2b = img(inverse(T1), {3, 4})
    print("C/300 S5 control, C_1-tube frame:")
    res, why = analyse(n, m1, m2, E1, E2, m2b, E2b, H, 0)
    assert res and res["eps"] == 1 and res["common"] == [] and not res["cyc_preserves_R2"], why
    # the same datum with the roles of the tubes exchanged (C_2-tube frame)
    Hb = compose(inverse(T2), T1)
    m1b = compose(compose(inverse(T2), m1p), T2); E1b = img(inverse(T2), {1, 2})
    print("C/300 S5 control, C_2-tube frame:")
    res2, why = analyse(n, m2, m1, E2, E1, m1b, E1b, Hb, 0)
    assert res2 and res2["common"] == [], why
    print("(a1) PASS: S5 control satisfies H1-H7, eps=1 > r=0, common set empty in both tube frames")

# ---------- (a2) exhaustive search, small mu ----------------------------------
def all_perms(n): return [tuple(p) for p in itertools.permutations(range(n))]
def search(n, max_r):
    P = all_perms(n)
    best = {}
    cnt = 0
    for m1 in P:
        for m2 in P:
            if compose(m1, m2) != compose(m2, m1): continue
            s1, s2 = supp(m1), supp(m2)
            if s1 & s2: continue
            # minimal missing sets = supports plus optional fixed sheets kept small
            rest = [i for i in range(n) if i not in s1 | s2]
            for k1 in range(0, 2):
              for X1 in itertools.combinations(rest, k1):
                E1 = s1 | frozenset(X1)
                rest2 = [i for i in rest if i not in X1]
                for k2 in range(0, 2):
                  for X2 in itertools.combinations(rest2, k2):
                    E2 = s2 | frozenset(X2)
                    ok, _ = local_ok(m1, m2, E1, E2, n)
                    if not ok: continue
                    for H in P:
                        m2b = compose(compose(H, m2), inverse(H)); E2b = img(H, E2)
                        ok, _ = local_ok(m1, m2b, E1, E2b, n)
                        if not ok: continue
                        for r in range(0, max_r + 1):
                            res, why = analyse(n, m1, m2, E1, E2, m2b, E2b, H, r, verbose=False)
                            if res is None: continue
                            cnt += 1
                            key = (res["e1"], res["e2"], res["D1"], res["D2"], r)
                            v = (res["eps"], len(res["common"]))
                            best.setdefault(key, set()).add(v)
    return cnt, best

def part_a2():
    for n in (3, 4, 5):
        cnt, best = search(n, max_r=2)
        print("mu=%d: %d valid data (H1-H7). (e1,e2,D1,D2,r) -> {(eps,|common|)}" % (n, cnt))
        fails = 0
        for key in sorted(best):
            vals = sorted(best[key])
            flag = any(c == 0 for _, c in vals)
            fails += flag
            print("  ", key, vals, "<-- bound 1+r FAILS for some datum" if flag else "")
        print("mu=%d: profiles with an empty common set: %d of %d" % (n, fails, len(best)))

# ---------- (c) wrong-frame control ------------------------------------------
def part_c():
    n = 5
    m1 = perm_from_cycles(n, [(0, 1)]); m2 = perm_from_cycles(n, [(2, 3)])
    E1, E2 = frozenset({0, 1}), frozenset({2, 3})
    # forest-compatible datum: cycle holonomy trivial on R_2 -> bound holds
    H = perm_from_cycles(n, [])
    res, _ = analyse(n, m1, m2, E1, E2, m2, E2, H, 0, require_transitive=False)
    assert res["common"] == [4]  # transitivity must come from other tube loops (cusp/infinity)
    # replace the C_1 connector to y_2 by a NON-tube path g: E1 is not preserved
    g = perm_from_cycles(n, [(1, 4)])          # moves a C_1-missing sheet onto the source sheet
    m1w = compose(compose(g, m1), inverse(g)); E1w = img(g, E1)
    A1 = fix([m1, m2], n) - E1 - E2; A2w = fix([m1w, m2], n) - E1w - E2
    print("(c) wrong-frame: E1 ->", sorted(E1w), " A1 =", sorted(A1), " A2 (rewhiskered) =", sorted(A2w),
          " common =", sorted(A1 & A2w))
    assert not (A1 & A2w)
    print("(c) PASS: a non-tube connector destroys the shared sheet even with trivial cycle holonomy")

if __name__ == "__main__":
    random.seed(0)
    control_c300()
    part_c()
    part_a2()
