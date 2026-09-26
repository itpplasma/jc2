for K in ["cusp","tac","lines3","twopar","para2","a4"] do
  Read(Concatenation("R_", K, ".g"));
  S := Range(IsomorphismSimplifiedFpGroup(G));
  Print(K, ": comp ", comp, " H1 ", AbelianInvariants(G), " simplified ", Length(GeneratorsOfGroup(S)), " gens ", RelatorsOfFpGroup(S), "\n");
od;
QUIT;
