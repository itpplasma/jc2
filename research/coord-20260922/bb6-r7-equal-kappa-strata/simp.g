# For each file: simplify with GAP Tietze, map meridian words, test literal commutation
# of the images of mC and mD generators after simplification (printing relators).
for fn in ["g_1_0_0_2_c1_p0.g","g_2_0_3_1_c1_p0.g"] do
  Read(Concatenation("../bb5-r7-equal-kappa-zvk/",fn));
  iso:=IsomorphismSimplifiedFpGroup(G);;
  H:=Range(iso);;
  Print(fn," ngens ",Length(GeneratorsOfGroup(H)),"\n");
  Print(" rels ",RelatorsOfFpGroup(H),"\n");
  Print(" mC ",List(mC,w->Image(iso,MappedWord(w,FreeGeneratorsOfFpGroup(G),GeneratorsOfGroup(G)))),"\n");
  Print(" mD ",List(mD,w->Image(iso,MappedWord(w,FreeGeneratorsOfFpGroup(G),GeneratorsOfGroup(G)))),"\n");
od;
QUIT;
