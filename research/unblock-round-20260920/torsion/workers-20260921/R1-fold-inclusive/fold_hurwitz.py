# fold_hurwitz.py WORDSFILE DEPTH [MAXDIRTY] [gapdir] -- BFS over Hurwitz moves of the factorization (convention of
# W2 chain.py: (a,b)->(b, b^-1 a b) transports X_a to X_a.b; (a,b)->(a b a^-1, a) transports X_b to X_b.a^-1);
# evaluates the fold-inclusive chain for every base sheet; reports clean/dirty counts and writes GAP files for
# the first MAXDIRTY dirty factorizations (relators from the moved factorization; same group G).
import sys, os, json
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freegrp as F
from fold_chain import load, factor_gens, kind, chain, idx, gap_word

def move(n, words, hyper, pos, sign):
    a, b = words[pos], words[pos + 1]; w = list(words); h = []
    if sign > 0:
        w[pos], w[pos + 1] = b, F.mul(F.inv(b), a, b)
        for (i, kd, X) in hyper:
            if i == pos: h.append((pos + 1, kd, [F.act(n, x, b) for x in X]))
            elif i == pos + 1: h.append((pos, kd, X))
            else: h.append((i, kd, X))
    else:
        w[pos], w[pos + 1] = F.mul(a, b, F.inv(a)), a
        for (i, kd, X) in hyper:
            if i == pos: h.append((pos + 1, kd, X))
            elif i == pos + 1: h.append((pos, kd, [F.act(n, x, F.inv(a)) for x in X]))
            else: h.append((i, kd, X))
    return w, sorted(h)

def key(n, words):
    return tuple(tuple(tuple(F.act(n, [j], w)) for j in range(1, n + 1)) for w in words)

def main():
    data = load(sys.argv[1]); n = data["n"]; depth = int(sys.argv[2])
    maxdirty = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    gapdir = sys.argv[4] if len(sys.argv) > 4 else None
    words0 = [list(w) for w in data["words"]]
    pieces = data["pieces"]
    hyper0 = sorted((i, kind(pc), factor_gens(n, pc)) for i, pc in enumerate(pieces) if kind(pc) != "node")
    kinds0 = {i: kind(pc) for i, pc in enumerate(pieces)}
    seen = {key(n, words0): 0}; Q = deque([(words0, hyper0, [], 0)])
    stats = dict(clean=0, dirty=0, dirty_some_j0=0); written = 0
    while Q:
        words, hyper, path, d = Q.popleft()
        res = {}
        for j0 in range(1, n + 1):
            ch = chain(n, hyper, j0)
            H_all = [x for lab in ch["order"] for x in ch["Xch"][lab]]
            res[j0] = (idx(n, H_all)[0], ch["hypertree"], ch["covered"], ch)
        allclean = all(r[0] == 1 for r in res.values()); anydirty = any(r[0] != 1 for r in res.values())
        stats["clean" if allclean else "dirty"] += 1
        if anydirty and not allclean: stats["dirty_some_j0"] += 1
        if allclean and os.environ.get("PRINT_CLEAN") and path:
            print(f"   CLEAN (all j0) at moves {path}")
        if anydirty:
            print(f"   DIRTY at moves {path}: fibre index per j0 = {{{', '.join(f'{j}: {r[0]}' for j, r in res.items())}}}")
            if gapdir and written < maxdirty:
                j0 = min(j for j, r in res.items() if r[0] != 1); ch = res[j0][3]
                kinds = {i: kd for (i, kd, X) in hyper}
                rels = [f"{gap_word(F.act(n, [j], w))}*g{j}^-1" for w in words for j in range(1, n + 1)]
                H_all = [x for lab in ch["order"] for x in ch["Xch"][lab]]
                H_badthru = [x for lab in ch["order"] if kinds[lab] == "bad" for x in ch["Xch"][lab]]
                tag = f"{data['name']}_hw{'_'.join(f'{p}{'p' if s > 0 else 'm'}' for p, s in path)}_j{j0}"
                with open(os.path.join(gapdir, tag + ".g"), "w") as f:
                    f.write(f"FG := FreeGroup({n});; " + " ".join(f"g{j} := FG.{j};;" for j in range(1, n + 1)) + "\n")
                    f.write("rels := [" + ", ".join(rels) + "];;\nG := FG / rels;;\ngens := GeneratorsOfGroup(G);;\n")
                    f.write("imG := function(w) return MappedWord(w, GeneratorsOfGroup(FG), gens); end;;\n")
                    f.write("H_all := [" + ", ".join(gap_word(w) for w in H_all) + "];;\n")
                    f.write("H_badthru := [" + ", ".join(gap_word(w) for w in H_badthru) + "];;\nH_badonly := [];;\n")
                    f.write("foldfac := [" + ", ".join("[" + ", ".join(gap_word(w) for w in ch["Xch"][lab]) + "]" for lab in ch["order"] if kinds[lab] == "fold") + "];;\n")
                    f.write("badfac := [" + ", ".join("[" + ", ".join(gap_word(w) for w in ch["Xch"][lab]) + "]" for lab in ch["order"] if kinds[lab] == "bad") + "];;\n")
                print(f"      wrote {tag}.g (j0={j0})"); written += 1
        if d < depth:
            for pos in range(len(words) - 1):
                for sign in (1, -1):
                    w2, h2 = move(n, words, hyper, pos, sign); k2 = key(n, w2)
                    if k2 not in seen and all(len(x) < 400 for x in w2):
                        seen[k2] = d + 1; Q.append((w2, h2, path + [(pos, sign)], d + 1))
    print(f"== {data['name']}: depth {depth}: factorizations {len(seen)}, all-j0-clean {stats['clean']}, dirty (some j0) {stats['dirty']}")

if __name__ == "__main__":
    main()
