# fold_chain.py WORDSFILE [j0|all] [gapdir] -- fold-inclusive chain configuration of a braid-monodromy
# factorization (pieces: bad = expsum not in {1,2}; fold = expsum 1 on 2 strands; node = expsum 2).
# Fibre level (Stallings folding, exact): index of H_all = <X_t^ch : t bad or fold>, of H_badthru =
# <X_t^ch : t bad> (bad factors based THROUGH the fold chain) and of H_badonly (bad-only chain,
# folds ignored) in F_n.  Writes a GAP file with G = F_n/<<g.beta = g>> and these subgroups.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freegrp as F

def load(path):
    ns = {}; exec(open(path).read(), ns); return ns["DATA"]

def factor_gens(n, piece):
    ginv = [-a for a in reversed(piece["gamma"])]
    return [F.act(n, [a], ginv) for a in piece["strands"]]

def kind(pc):
    if pc["expsum"] == 2 and len(pc["strands"]) == 2: return "node"
    if pc["expsum"] == 1 and len(pc["strands"]) == 2: return "fold"
    return "bad"

def chain(n, hyper, j0):
    """hyper: list of (label, kind, Xgens). Returns dict: Xch per label, order, hypertree flag, acquired."""
    S = {lab: F.cluster(F.core_graph(n, X), n) for (lab, kd, X) in hyper}
    acquired = {j0: [j0]}; Xch = {}; seq = []; ok = True; owner = {j0: None}; attach = {}
    remaining = [h for h in hyper]
    while remaining:
        progressed = False
        for h in list(remaining):
            lab, kd, X = h
            common = [j for j in S[lab] if j in acquired]
            if not common: continue
            if len(common) != 1: ok = False
            j = common[0]
            v = F.conjugator_containing(n, X, j); u = acquired[j]
            c = F.mul(u, F.inv(v)); Xc = [F.conj(c, x) for x in X]
            Xch[lab] = Xc; attach[lab] = (j, F.conj(u, [j]), owner[j])
            for jp in S[lab]:
                if jp not in acquired: acquired[jp] = F.conjugator_containing(n, Xc, jp); owner[jp] = lab
            remaining.remove(h); seq.append(lab); progressed = True; break
        if not progressed: ok = False; break
    return dict(Xch=Xch, order=seq, hypertree=ok, covered=len(acquired) == n, clusters=S, unattached=[h[0] for h in remaining], attach=attach)

def idx(n, gens):
    adj = F.core_graph(n, gens); return F.index(adj, n), F.rank(adj)

def gap_word(w):
    return "*".join((f"g{a}" if a > 0 else f"g{-a}^-1") for a in w) if w else "One(FG)"

def main():
    path = sys.argv[1]; data = load(path); n = data["n"]
    sel = sys.argv[2] if len(sys.argv) > 2 else "all"
    gapdir = sys.argv[3] if len(sys.argv) > 3 else None
    pieces = data["pieces"]
    hyper = [(i, kind(pc), factor_gens(n, pc)) for i, pc in enumerate(pieces) if kind(pc) != "node"]
    kinds = {i: kind(pc) for i, pc in enumerate(pieces)}
    print(f"== {data['name']}: n={n}, s={data['s']}, factors={len(pieces)}, kinds={[kinds[i] for i in range(len(pieces))]}")
    print("   clusters:", {lab: F.cluster(F.core_graph(n, X), n) for (lab, kd, X) in hyper})
    # (F1, exact in F_n) for each fold piece with X = [x, y] and loop word beta_f: x.beta_f = x y x^-1 and y.beta_f = x,
    # so the ZvK relations g.beta_f = g force y = x in G (Lemma F in the ZvK model).
    f1 = [(lab, F.act(n, X[0], data["words"][lab]) == F.mul(X[0], X[1], F.inv(X[0])) and F.act(n, X[1], data["words"][lab]) == X[0])
          for (lab, kd, X) in hyper if kd == "fold"]
    print("   (F1) fold pieces: x.beta = x y x^-1 and y.beta = x in F_n:", f1)
    j0s = range(1, n + 1) if sel == "all" else [int(sel)]
    summary = {}
    for j0 in j0s:
        ch = chain(n, hyper, j0)
        H_all = [x for lab in ch["order"] for x in ch["Xch"][lab]]
        H_badthru = [x for lab in ch["order"] if kinds[lab] == "bad" for x in ch["Xch"][lab]]
        chb = chain(n, [h for h in hyper if h[1] == "bad"], j0)
        H_badonly = [x for lab in chb["order"] for x in chb["Xch"][lab]]
        ia, ra = idx(n, H_all); ib, rb = idx(n, H_badthru); io, ro = idx(n, H_badonly)
        # (F2, exact) each fold chain factor contains the acquired meridian of its attaching sheet, which was acquired
        # from an earlier chain factor (bad or fold); by F1 its G-image is that cyclic group.
        f2 = all(F.contains(F.core_graph(n, ch["Xch"][lab]), ch["attach"][lab][1]) and
                 (ch["attach"][lab][2] is None or F.contains(F.core_graph(n, ch["Xch"][ch["attach"][lab][2]]), ch["attach"][lab][1]))
                 for lab in ch["order"] if kinds[lab] == "fold")
        summary[j0] = dict(all=(ia, ra), badthru=(ib, rb), badonly=(io, ro), hypertree=ch["hypertree"], covered=ch["covered"], order=ch["order"])
        print(f"   j0={j0}: order={ch['order']} hypertree={ch['hypertree']} covered={ch['covered']} F2={f2} | fibre index: H_all={ia} (rank {ra}), H_badthru={ib} (rank {rb}), H_badonly={io} (rank {ro}) [badonly attached {chb['order']}, unattached {chb['unattached']}]")
        if gapdir:
            rels = []
            for w in data["words"]:
                for j in range(1, n + 1):
                    img = F.act(n, [j], w)
                    rels.append(f"{gap_word(img)}*g{j}^-1")
            fname = os.path.join(gapdir, f"{data['name']}_j{j0}.g")
            with open(fname, "w") as f:
                f.write(f"# {data['name']} j0={j0}: G = F_{n}/<<g.beta=g>>; chain subgroups (fold-inclusive)\n")
                f.write(f"FG := FreeGroup({n});; " + " ".join(f"g{j} := FG.{j};;" for j in range(1, n + 1)) + "\n")
                f.write("rels := [" + ", ".join(rels) + "];;\nG := FG / rels;;\n")
                f.write("gens := GeneratorsOfGroup(G);; " + " ".join(f"G{j} := gens[{j}];;" for j in range(1, n + 1)) + "\n")
                f.write("imG := function(w) return MappedWord(w, GeneratorsOfGroup(FG), gens); end;;\n")
                f.write("H_all := [" + ", ".join(gap_word(w) for w in H_all) + "];;\n")
                f.write("H_badthru := [" + ", ".join(gap_word(w) for w in H_badthru) + "];;\n")
                f.write("H_badonly := [" + ", ".join(gap_word(w) for w in H_badonly) + "];;\n")
                f.write("foldfac := [" + ", ".join("[" + ", ".join(gap_word(w) for w in ch["Xch"][lab]) + "]" for lab in ch["order"] if kinds[lab] == "fold") + "];;\n")
                f.write("badfac := [" + ", ".join("[" + ", ".join(gap_word(w) for w in ch["Xch"][lab]) + "]" for lab in ch["order"] if kinds[lab] == "bad") + "];;\n")
                f.write(f"kinds := {json.dumps([kinds[i] for i in range(len(pieces))])};; order := {json.dumps([o+1 for o in ch['order']])};;\n")
            print(f"      wrote {fname}")
    return summary

if __name__ == "__main__":
    main()
