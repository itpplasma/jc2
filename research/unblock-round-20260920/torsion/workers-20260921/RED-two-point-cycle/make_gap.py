#!/usr/bin/env python3
"""Write gap_lowindex.g: G = <g1..g4 | w = g_j> and all transitive actions of degree <= N."""
import json, sys
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
W = json.load(open("words.json"))
def gw(word): return "AssocWordByLetterRep(FamilyObj(f.1), %s)" % (word if word else "[]")
lines = ["f := FreeGroup(\"g1\",\"g2\",\"g3\",\"g4\");;", "rels := [];;"]
for w, j in W["relations"]:
    lines.append("Add(rels, %s * f.%d^-1);;" % (gw(w), j))
lines += ["G := f / rels;;", "Print(\"abelian invariants \", AbelianInvariants(G), \"\\n\");",
          "L := LowIndexSubgroupsFpGroup(G, %d);;" % N,
          "Print(\"subgroups of index <= %d: \", Length(L), \"\\n\");" % N,
          "out := OutputTextFile(\"reps.txt\", false);; SetPrintFormattingStatus(out, false);;",
          "for H in L do n := Index(G, H); if n > 1 then hom := FactorCosetAction(G, H);",
          "  imgs := List(GeneratorsOfGroup(G), g -> ListPerm(Image(hom, g), n));",
          "  AppendTo(out, n, \" \", imgs, \"\\n\"); fi; od;", "CloseStream(out);", "QUIT;"]
open("gap_lowindex.g", "w").write("\n".join(lines) + "\n")
print("wrote gap_lowindex.g with", len(W["relations"]), "relators, N =", N)
