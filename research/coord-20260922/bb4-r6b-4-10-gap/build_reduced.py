import sys
sys.path.insert(0, "/home/ert/proj/jc2/research/unblock-round-20260920/torsion/workers-20260921/SI-bridge-B")
from wirtinger_cable import wirtinger, cable_word

def winv(w):
    return [(g, -s) for (g, s) in reversed(w)]

def wconj(base_word, sign, w):
    return (base_word if sign == 1 else winv(base_word)) + w + (winv(base_word) if sign == 1 else base_word)

def reduce_ids(n, word):
    """Replay the same crossing sequence as wirtinger(), but track each arc-id's
    word in the base n generators, so ids beyond n can be eliminated."""
    cur = list(range(1, n + 1))
    id2word = {i: [(i, 1)] for i in range(1, n + 1)}
    ngen = n
    for s in word:
        i = abs(s)
        pi, pj = i - 1, i
        if s > 0:
            over, under, sign = cur[pi], cur[pj], +1
        else:
            over, under, sign = cur[pj], cur[pi], -1
        ngen += 1
        new = ngen
        id2word[new] = wconj(id2word[over], sign, id2word[under])
        if s > 0:
            cur[pj], cur[pi] = over, new
        else:
            cur[pi], cur[pj] = over, new
    return id2word

def gap_word(w, gname="G"):
    out = []
    for (g, s) in w:
        if out and out[-1][0] == g:
            out[-1] = (g, out[-1][1] + s)
        else:
            out.append([g, s])
    parts = []
    for g, s in out:
        if s == 0:
            continue
        parts.append("%s.%d^%d" % (gname, g, s) if s != 1 else "%s.%d" % (gname, g))
    if not parts:
        return "One(%s)" % gname
    return "*".join(parts)

if __name__ == "__main__":
    s, a = 5, 17
    n = 4
    word = cable_word(s, a)
    ngen, rels, closure, lam_bb, w = wirtinger(n, word)
    id2word = reduce_ids(n, word)
    rel_lines = []
    for (final_id, init) in closure:
        if final_id == init:
            continue
        w_final = id2word[final_id]
        rel_lines.append("(%s)*G.%d^-1" % (gap_word(w_final), init))
    lam_word = []
    for (o, sg) in lam_bb:
        lam_word += (id2word[o] if sg == 1 else winv(id2word[o]))
    out = []
    out.append("G := FreeGroup(4);")
    out.append("rels := [%s];" % ", ".join(rel_lines))
    out.append("G := G/rels;")
    out.append("mu := G.1;")
    out.append("lam_bb_plus := (%s);" % gap_word(lam_word))
    out.append("writhe := %d;" % w)
    open("presentation_reduced.g", "w").write("\n".join(out) + "\n")
    print("wrote reduced presentation: 4 gens, %d relators" % len(rel_lines))
    print("lam word length:", len(lam_word))
