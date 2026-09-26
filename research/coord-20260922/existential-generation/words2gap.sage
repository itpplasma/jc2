# words2gap.sage TAG DATAFILE -> TAG.g : as bm2gap.sage, but the braid monodromy is read from a frozen
# R1-straight-arm data file (sirocco braid words of a geometric basis, one per critical value).
import sys
from sage.schemes.curves.zariski_vankampen import conjugate_positive_form
tag = sys.argv[1]
exec(open(sys.argv[2]).read())
n = DATA["n"]; BG = BraidGroup(n)
bm = [BG(w) for w in DATA["words"]]
p = DATA["p"]; q = DATA["q"]
FG = FreeGroup(n)
rels = []
events = []
for j, b in enumerate(bm):
    for x0 in FG.gens():
        r = (x0 * b) * x0^-1
        if r != FG.one(): rels.append(r)
    for alpha, gl in conjugate_positive_form(b):
        g = prod(gl) if gl else b.parent().one()
        word = list(alpha.Tietze())
        strands = sorted(set([abs(a) - 1 for a in word] + [abs(a) for a in word]))
        gens = [FG.gen(s) * g^-1 for s in strands]
        events.append((j, word, gens))
def gw(w):
    tz = w.Tietze()
    return "One(F)" if len(tz) == 0 else "*".join(("g[%d]" % a) if a > 0 else ("g[%d]^-1" % (-a)) for a in tz)
with open(tag + ".g", "w") as fh:
    fh.write("# %s p=%s q=%s n=%d critical=%d\n" % (tag, p, q, n, len(bm)))
    fh.write("F := FreeGroup(%d);; g := GeneratorsOfGroup(F);;\n" % n)
    fh.write("G := F / [%s];;\n" % ",\n ".join(gw(r) for r in rels))
    fh.write("EVTS := [%s];;\n" % ",\n ".join("[%d, %s, [%s]]" % (j, str(w), ", ".join(gw(x) for x in gs)) for j, w, gs in events))
print(tag, "n =", n, "critical values", len(bm), "events", len(events))
from collections import Counter
print(Counter(tuple(w) if len(set(w)) > 1 else (w[0], len(w)) for _, w, _ in events))
