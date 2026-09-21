#!/usr/bin/env python3
"""Two-point-cycle analysis of every transitive action of G = pi_1(A2 \\ D)
for the exact two-cubic control (reps.txt from GAP, words.json from Hurwitz).
Right actions: point^perm; a word acts as the product of generator images
in reading order (path composition).  Sets are subsets of {0..mu-1}.

Frames: R-frame at y_1 with whisker to the tube points v_{1,y1}, v_{2,y1}
(both equivalent to the vertical whisker), K_{y1} = <g1,g2>; y_2 vertical
frame K_{y2} = <g3,g4>; w1/w1p = C_1 tube connectors y1->y2 (two arcs),
w2/w2p = C_2 tube connectors.
"""
import json, itertools, sys

W = json.load(open("words.json"))["loops"]
def parse_reps():
    out = []
    for line in open("reps.txt"):
        n, rest = line.split(" ", 1)
        imgs = json.loads(rest.replace(" ", ""))
        out.append((int(n), [tuple(x - 1 for x in p) for p in imgs]))
    return out
def perm_of_word(word, gens, n):
    p = list(range(n))
    for g in word:
        q = gens[abs(g) - 1]
        if g < 0:
            inv = [0] * n
            for i, j in enumerate(q): inv[j] = i
            q = inv
        p = [q[p[i]] for i in range(n)]
    return tuple(p)
def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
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
def mult(p, q): return tuple(q[p[i]] for i in range(len(p)))   # first p then q

def local_check(m1, m2, E1, E2, n):
    """C/126 separation and orbitwise (L) at an ordinary node."""
    if E1 & E2: return "separation"
    for O in orbits([m1, m2], n):
        a, b = bool(O & E1), bool(O & E2)
        if a and b: return "(L) two branches missing on one orbit"
        if a and any(m2[i] != i for i in O): return "(L) other meridian moves a missing orbit"
        if b and any(m1[i] != i for i in O): return "(L) other meridian moves a missing orbit"
    return "ok"

def analyse(n, gens, extra1=(), extra2=()):
    w = {k: perm_of_word(v, gens, n) for k, v in W.items()}
    g1, g2, g3, g4 = gens
    G1 = [g1, w["l1_cusp"], w["l1_y1"], w["l1_y2"]]
    G2 = [g2, w["l2_y1"], w["l2_y2"], w["l2_nodeA"], w["l2_nodeB"]]
    O1, O2 = orbits(G1, n), orbits(G2, n)
    E1 = frozenset().union(*[O for O in O1 if O & supp(g1)], *extra1) if any(O & supp(g1) for O in O1) or extra1 else frozenset()
    E2 = frozenset().union(*[O for O in O2 if O & supp(g2)], *extra2) if any(O & supp(g2) for O in O2) or extra2 else frozenset()
    Om = frozenset(range(n))
    res = {"mu": n, "e1": len(E1), "e2": len(E2)}
    if not E1 or not E2: res["reject"] = "a component has no missing sheet"; return res
    # y_1 (R frame): checks and source set
    res["y1"] = local_check(g1, g2, E1, E2, n)
    A1 = fix([g1, g2], n) - E1 - E2; res["n1"] = len(A1); res["D1"] = n - len(E1) - len(E2) - len(A1)
    # y_2 vertical frame via the two tube connectors (arc choices independent)
    out = {}
    for a1, a2 in (("w1", "w2"), ("w1", "w2p"), ("w1p", "w2"), ("w1p", "w2p")):
        T1, T2 = w[a1], w[a2]
        E1b, E2b = act(E1, T1), act(E2, T2)
        chk = local_check(g3, g4, E1b, E2b, n)
        A2 = fix([g3, g4], n) - E1b - E2b
        D2 = n - len(E1b) - len(E2b) - len(A2)
        # C_1-tube frame at y_1: pull y_2 data back through T1
        A2p = act(A2, inverse(T1)); E2p = act(E2b, inverse(T1))
        common = A1 & A2p; eps = len(A1 & E2p)
        # C_2-tube frame
        A2q = act(A2, inverse(T2)); E1q = act(E1b, inverse(T2))
        common_q = A1 & A2q; eps_q = len(A1 & E1q)
        out[a1 + "," + a2] = dict(y2=chk, n2=len(A2), D2=D2, eps_C1frame=eps, common_C1frame=len(common),
                                  eps_C2frame=eps_q, common_C2frame=len(common_q),
                                  h_preserves_R2=(E2p == E2), h_preserves_R1=(E1q == E1))
    res["cycle"] = out
    # cusp of C_1 (b=1): tube-whiskered local group <cusp_a, cusp_b>, retained set R_1
    nc = len(fix([w["cusp_a"], w["cusp_b"]], n) - E1); res["n_cusp"] = nc; res["D_cusp"] = n - len(E1) - nc
    # node of C_2 (b=2): local group <node_a, node_b>, branch A retained set R_2, branch B: E_B = E2^thetaA
    EB = act(E2, w["thetaA"]); res["node_sep"] = "ok" if not (EB & E2) else "branches share missing sheets"
    res["node_L"] = local_check(w["node_a"], w["node_b"], E2, EB, n)
    nn = len(fix([w["node_a"], w["node_b"]], n) - E2 - EB); res["n_node"] = nn; res["D_node"] = n - 2 * len(E2) - nn
    D2 = out["w1,w2"]["D2"]
    res["ledger_lhs"] = len(E1) + len(E2) + res["D1"] + D2 + res["D_cusp"] + res["D_node"]
    res["ledger_ok"] = (res["ledger_lhs"] == n - 1)
    return res

def variants(n, gens):
    """All choices of extra order-one missing orbits (tube-group orbits not meeting the support)."""
    w = {k: perm_of_word(v, gens, n) for k, v in W.items()}
    g1, g2 = gens[0], gens[1]
    O1 = [O for O in orbits([g1, w["l1_cusp"], w["l1_y1"], w["l1_y2"]], n) if not (O & supp(g1))]
    O2 = [O for O in orbits([g2, w["l2_y1"], w["l2_y2"], w["l2_nodeA"], w["l2_nodeB"]], n) if not (O & supp(g2))]
    for k1 in range(len(O1) + 1):
        for X1 in itertools.combinations(O1, k1):
            for k2 in range(len(O2) + 1):
                for X2 in itertools.combinations(O2, k2):
                    yield X1, X2

if __name__ == "__main__":
    reps = parse_reps()
    print("transitive actions:", len(reps), "degrees:", sorted(set(n for n, _ in reps)))
    summary = []
    seen = 0
    for idx, (n, gens) in enumerate(reps):
      for X1, X2 in variants(n, gens):
        r = analyse(n, gens, X1, X2); r["extra"] = (len(X1), len(X2)); seen += 1
        summary.append(r)
        if "reject" in r: continue
        # print only data passing every local hypothesis at both nodes and the C_2 node
        if not (r["y1"] == "ok" and all(v["y2"] == "ok" for v in r["cycle"].values()) and r["node_sep"] == "ok" and r["node_L"] == "ok"):
            continue
        c = r["cycle"]["w1,w2"]
        flag = ("CYCLE-BREAK" if (c["eps_C1frame"] > 0 or c["eps_C2frame"] > 0) else "")
        print("#%2d mu=%d e=(%d,%d) n1=%d n2=%d D=(%d,%d,cusp %d,node %d) y1:%s y2:%s node:%s/%s ledger %d vs %d %s | eps(C1,C2)=(%d,%d) common=(%d,%d) hR2=%s hR1=%s %s" % (
            idx, n, r["e1"], r["e2"], r["n1"], c["n2"], r["D1"], c["D2"], r["D_cusp"], r["D_node"], r["y1"], c["y2"],
            r["node_sep"], r["node_L"], r["ledger_lhs"], n - 1, "OK" if r["ledger_ok"] else "--",
            c["eps_C1frame"], c["eps_C2frame"], c["common_C1frame"], c["common_C2frame"], c["h_preserves_R2"], c["h_preserves_R1"], flag))
    print("data examined (rep x missing-orbit choices):", seen)
    json.dump(summary, open("analysis.json", "w"), indent=0, default=str)
