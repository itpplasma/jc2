# usage: gap -q -c 'KIND:="k3c";' rels_dump.g  -> writes rels_<KIND>.txt: simplified relators as letter lists,
# then the simplified images of the fibre meridians (letter lists) and their component labels.
Read(Concatenation("G_", KIND, ".g"));
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
out := Concatenation("rels_", KIND, ".txt");;
PrintTo(out, List(RelatorsOfFpGroup(S), LetterRepAssocWord), "\n");
AppendTo(out, List(GeneratorsOfGroup(G), g -> LetterRepAssocWord(UnderlyingElement(Image(iso, g)))), "\n");
AppendTo(out, comp, "\n");
QUIT;
