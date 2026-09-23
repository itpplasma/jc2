from sage.all import FreeGroup
from braid_presentation import cable_word, braid_group_presentation
import sys

s, a, outname = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
word = cable_word(s, a)
F, rels = braid_group_presentation(4, word)

gens = list(F.gens())


def to_gap_word(w):
    parts = []
    for g, e in w.syllables():
        i = gens.index(g) + 1
        parts.append("x%d^%d" % (i, e) if e != 1 else "x%d" % i)
    return "*".join(parts) if parts else "One(F)"

with open(outname, "w") as f:
    f.write("F := FreeGroup(4);;\n")
    f.write("x1:=F.1;; x2:=F.2;; x3:=F.3;; x4:=F.4;;\n")
    relwords = []
    for r in rels:
        relwords.append(to_gap_word(r))
    f.write("rels := [\n")
    f.write(",\n".join(relwords))
    f.write("\n];;\n")
    f.write("G := F / rels;;\n")
