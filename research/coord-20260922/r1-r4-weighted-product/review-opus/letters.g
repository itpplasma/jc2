Read(Concatenation("R_", NAME, ".g"));
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
PrintTo(Concatenation("L_", NAME, ".txt"), List(RelatorsOfFpGroup(S), LetterRepAssocWord), "\n",
  List(GeneratorsOfGroup(G), g -> LetterRepAssocWord(UnderlyingElement(Image(iso, g)))), "\n",
  List(FreeGeneratorsOfFpGroup(S), String), "\n", comp, "\n");
QUIT;
