#!/usr/bin/env python3
"""Independent re-implementation of W3's analysis for transitive actions of
G = pi_1(A2 \\ D), D = {y^2=x^3} u {y^2=(x+3)(x-3/2)^2}  (W3's exact
two-cubic control; words and loop dictionary frozen in W3's words.json),
extended to degree <= 12 and to the global tests

  * ledger  e1+e2+Delta_y1+Delta_y2+Delta_cusp+Delta_node = mu-1  (chi(X)=1),
  * output of retained data for the pi_1(X)=1 test (pi1_test.g).

Usage: analyse_actions.py WORDS.json REPS.txt [REPS2.txt ...] > table
Right actions (point^perm); a word acts left-to-right (path composition);
GAP lists are 1-based, converted to 0-based here.
"""
import json, itertools, sys

W = json.load(open(sys.argv[1]))["loops"]

def parse(fn):
    out = []
    for line in open(fn):
        n, rest = line.split(" ", 1)
        imgs = json.loads(rest.replace(" ", ""))
        out.append((int(n), [tuple(x - 1 for x in p) for p in imgs]))
    return out
def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
def word_perm(word, gens, n):
    p = list(range(n))
    for g in word:
        q = gens[abs(g) - 1] if g > 0 else inverse(gens[abs(g) - 1])
        p = [q[p[i]] for i in range(n)]
    return tuple(p)
def act(S, p): return frozenset(p[s] for s in S)
def supp(p): return frozenset(i for i in range(len(p)) if p[i] != i)
def fix(ps, n): return frozenset(i for i in range(n) if all(p[i] == i for p in ps))
def orbits(gens, n):
    seen, out = set(), []
    for s in range(n):
        if s in seen: continue
        orb, st = {s}, [s]
        while st:
            x = st.pop()
            for g in gens:
                if g[x] not in orb: orb.add(g[x]); st.append(g[x])
        seen |= orb; out.append(frozenset(orb))
    return out
def sep_L(ma, mb, Ea, Eb, n):
    """C/126 separation + orbitwise (L) at a point with two branches (a,b)."""
    if Ea & Eb: return False
    for O in orbits([ma, mb], n):
        a, b = bool(O & Ea), bool(O & Eb)
        if a and b: return False
        if a and any(mb[i] != i for i in O): return False
        if b and any(ma[i] != i for i in O): return False
    return True

ARCS = (("w1", "w2"), ("w1", "w2p"), ("w1p", "w2"), ("w1p", "w2p"))

def analyse(n, gens, X1, X2):
    w = {k: word_perm(v, gens, n) for k, v in W.items()}
    g1, g2, g3, g4 = gens
    G1 = [g1, w["l1_cusp"], w["l1_y1"], w["l1_y2"]]           # C_1 tube group image
    G2 = [g2, w["l2_y1"], w["l2_y2"], w["l2_nodeA"], w["l2_nodeB"]]
    E1 = frozenset().union(*[O for O in orbits(G1, n) if O & supp(g1)], *X1)
    E2 = frozenset().union(*[O for O in orbits(G2, n) if O & supp(g2)], *X2)
    if not E1 or not E2: return None
    if not (supp(g1) <= E1 and supp(g2) <= E2): return None
    if not all(act(E1, t) == E1 for t in G1) or not all(act(E2, t) == E2 for t in G2): return None
    res = dict(mu=n, e1=len(E1), e2=len(E2), R1=sorted(set(range(n)) - E1), R2=sorted(set(range(n)) - E2))
    ok = sep_L(g1, g2, E1, E2, n)
    A1 = fix([g1, g2], n) - E1 - E2
    res["n1"] = len(A1); res["D1"] = n - len(E1) - len(E2) - len(A1)
    cyc = {}
    for a1, a2 in ARCS:
        T1, T2 = w[a1], w[a2]
        E1b, E2b = act(E1, T1), act(E2, T2)
        ok = ok and sep_L(g3, g4, E1b, E2b, n)
        A2 = fix([g3, g4], n) - E1b - E2b
        D2 = n - len(E1b) - len(E2b) - len(A2)
        A2p, E2p = act(A2, inverse(T1)), act(E2b, inverse(T1))      # C_1-tube frame at y_1
        A2q, E1q = act(A2, inverse(T2)), act(E1b, inverse(T2))      # C_2-tube frame at y_1
        cyc[a1 + a2] = dict(n2=len(A2), D2=D2, eps1=len(A1 & E2p), eps2=len(A1 & E1q),
                            com1=len(A1 & A2p), com2=len(A1 & A2q))
    res["cycle"] = cyc
    nc = len(fix([w["cusp_a"], w["cusp_b"]], n) - E1); res["D_cusp"] = n - len(E1) - nc; res["n_cusp"] = nc
    EB = act(E2, w["thetaA"])
    ok = ok and sep_L(w["node_a"], w["node_b"], E2, EB, n)
    nn = len(fix([w["node_a"], w["node_b"]], n) - E2 - EB); res["D_node"] = n - 2 * len(E2) - nn; res["n_node"] = nn
    res["local_ok"] = ok
    D2 = cyc["w1w2"]["D2"]
    res["r"] = res["D_cusp"] + res["D_node"]
    res["ledger_lhs"] = len(E1) + len(E2) + res["D1"] + D2 + res["r"]
    res["ledger_ok"] = res["ledger_lhs"] == n - 1
    res["chi_X"] = 1 - (res["ledger_lhs"] - (n - 1))   # chi(X) = 1 - (ledger excess)
    return res

def variants(n, gens):
    w = {k: word_perm(v, gens, n) for k, v in W.items()}
    g1, g2 = gens[0], gens[1]
    O1 = [O for O in orbits([g1, w["l1_cusp"], w["l1_y1"], w["l1_y2"]], n) if not (O & supp(g1))]
    O2 = [O for O in orbits([g2, w["l2_y1"], w["l2_y2"], w["l2_nodeA"], w["l2_nodeB"]], n) if not (O & supp(g2))]
    for k1 in range(len(O1) + 1):
        for X1 in itertools.combinations(O1, k1):
            for k2 in range(len(O2) + 1):
                for X2 in itertools.combinations(O2, k2):
                    yield X1, X2

if __name__ == "__main__":
    reps = []
    for fn in sys.argv[2:]: reps += parse(fn)
    print("actions:", len(reps), "degrees:", sorted(set(n for n, _ in reps)))
    seen = local = ledger = both = 0
    gap_cases = []
    for idx, (n, gens) in enumerate(reps):
        for X1, X2 in variants(n, gens):
            r = analyse(n, gens, X1, X2)
            seen += 1
            if r is None: continue
            if r["local_ok"]: local += 1
            if r["ledger_ok"]: ledger += 1
            if r["local_ok"] and r["ledger_ok"]: both += 1
            if not r["local_ok"]: continue
            c = r["cycle"]
            e1 = [c[k]["eps1"] for k in c]; e2 = [c[k]["eps2"] for k in c]
            flag = "X-FAIL" if (min(e1) > r["r"] or min(e2) > r["r"]) else ""
            print("#%3d mu=%2d e=(%d,%d) n(y1,y2,cusp,node)=(%d,%d,%d,%d) Delta(y1,y2,cusp,node)=(%d,%d,%d,%d) ledger %2d vs %2d chi(X)=%2d %s | eps1 %s eps2 %s com1 %s com2 %s %s" % (
                idx, n, r["e1"], r["e2"], r["n1"], c["w1w2"]["n2"], r["n_cusp"], r["n_node"], r["D1"], c["w1w2"]["D2"],
                r["D_cusp"], r["D_node"], r["ledger_lhs"], n - 1, r["chi_X"], "LEDGER-OK" if r["ledger_ok"] else "ledger--",
                e1, e2, [c[k]["com1"] for k in c], [c[k]["com2"] for k in c], flag))
            gap_cases.append(dict(idx=idx, mu=n, gens=[[x + 1 for x in g] for g in gens], R1=[x + 1 for x in r["R1"]],
                                  R2=[x + 1 for x in r["R2"]], ledger_ok=r["ledger_ok"], eps1=e1, eps2=e2))
    print("data examined:", seen, " local_ok:", local, " ledger_ok:", ledger, " both:", both)
    json.dump(gap_cases, open("gap_cases.json", "w"))
