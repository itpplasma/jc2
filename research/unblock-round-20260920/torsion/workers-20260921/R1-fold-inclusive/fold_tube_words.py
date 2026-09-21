# fold_tube_words.py WORDSFILE j0 GAPFILE -- explicit tube-whiskered local groups K_t(tube) = c X_t^{(j')} c^{-1}
# (W1 (1.1)) for the fold-inclusive hypertree: base word beta_t = product of the standard loops (bad AND fold
# values) along the hypertree path from j0, each raised to the power carrying the entry sheet to the junction
# sheet; c = cocycle of g_{j0}.beta_t.  Appends H_tube (bad only), H_tube_all (bad+fold) and per-factor data
# to GAPFILE for the equality test against the chain configuration (u = 1 since the first chain factor contains g_{j0}).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freegrp as F
from fold_chain import load, factor_gens, kind, gap_word

def perm_of(n, braid):
    return {j: F.act(n, [j], braid)[len(F.act(n, [j], braid)) // 2] for j in range(1, n + 1)}

def cocycle(n, j0, braid):
    w = F.act(n, [j0], braid); L = len(w); assert L % 2 == 1 and w[L // 2] > 0
    return w[:L // 2], w[L // 2]        # c, j'

def main():
    data = load(sys.argv[1]); n = data["n"]; j0 = int(sys.argv[2]); gapfile = sys.argv[3]
    pieces = data["pieces"]; words = data["words"]
    hyper = [(i, kind(pc), factor_gens(n, pc)) for i, pc in enumerate(pieces) if kind(pc) != "node"]
    S = {lab: F.cluster(F.core_graph(n, X), n) for (lab, kd, X) in hyper}
    perms = {lab: perm_of(n, words[lab]) for (lab, kd, X) in hyper}
    # hypertree BFS with parents: acquired sheet -> (hyperedge that acquired it) ; root sheet j0 -> None
    owner = {j0: None}; parent = {}; junction = {}; order = []; remaining = list(hyper)
    while remaining:
        prog = False
        for h in list(remaining):
            lab = h[0]; common = [j for j in S[lab] if j in owner]
            if len(common) != 1: continue
            j = common[0]; parent[lab] = owner[j]; junction[lab] = j
            for jp in S[lab]:
                if jp not in owner: owner[jp] = lab
            order.append(lab); remaining.remove(h); prog = True; break
        if not prog: raise SystemExit("not a hypertree from j0")
    # base word for each hyperedge: path of hyperedges from root
    base = {}
    for lab in order:
        path = []; x = lab
        while x is not None: path.append(x); x = parent[x]
        path = path[::-1]                      # root-side first; the last element is lab itself
        word = []; entry = j0
        for i in range(len(path) - 1):
            e = path[i]; exit_ = junction[path[i + 1]]
            pw = perms[e]; cur = entry; k = 0
            while cur != exit_:
                cur = pw[cur]; k += 1; assert k <= n
            word = word + words[e] * k; entry = exit_
        base[lab] = (word, entry)
    K = {}
    for lab in order:
        X = dict((h[0], h[2]) for h in hyper)[lab]
        word, entry = base[lab]
        c, jp = cocycle(n, j0, word)
        assert jp == entry, (lab, jp, entry)
        v = F.conjugator_containing(n, X, jp)   # v g_jp v^-1 in X
        cv = F.mul(c, F.inv(v))
        K[lab] = [F.conj(cv, x) for x in X]
    kinds = {h[0]: h[1] for h in hyper}
    with open(gapfile, "a") as f:
        f.write("# tube-whiskered groups (W1 (1.1) with fold passes)\n")
        f.write("K_tube := [" + ", ".join("[" + ", ".join(gap_word(w) for w in K[lab]) + "]" for lab in order) + "];;\n")
        f.write("K_kind := " + str([kinds[lab] for lab in order]).replace("'", '"') + ";;\n")
        f.write("H_tube := Concatenation(List(Filtered([1..Length(K_tube)], i -> K_kind[i] = \"bad\"), i -> K_tube[i]));;\n")
        f.write("H_tube_all := Concatenation(K_tube);;\n")
        f.write(f"j0 := {j0};;\n")
    print(f"== {data['name']} j0={j0}: order={order} base words lengths={[len(base[l][0]) for l in order]} entry sheets={[base[l][1] for l in order]}; appended to {gapfile}")

if __name__ == "__main__":
    main()
