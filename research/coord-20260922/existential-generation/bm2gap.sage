# bm2gap.sage TAG "p(t)" "q(t)" -> TAG.g : fibre free group, ZvK relators, local events
# Curve C = image of t -> (p(t),q(t)); reduced equation F = Res_t(p-x, q-y) (monic in y up to const).
# Each braid of Sage's braid monodromy is split by conjugate_positive_form into commuting
# gamma*alpha*gamma^-1 pieces; the local generators of a piece are x_j * gamma^-1 for the strands j
# moved by alpha (validated later in GAP by the local relation type).
import sys
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
tag = sys.argv[1]
S.<t> = QQ[]
p = S(sage_eval(sys.argv[2], locals={'t': t})); q = S(sage_eval(sys.argv[3], locals={'t': t}))
T.<tt, x, y> = QQ[]
F = (p(tt) - x).resultant(q(tt) - y, tt)
R2.<X, Y> = QQ[]
F = R2(F(0, X, Y)); F = F / F.lc()
fac = F.factor()
assert len(fac) == 1 and fac[0][1] == 1, fac
bm, _, _, n = braid_monodromy(F)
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
