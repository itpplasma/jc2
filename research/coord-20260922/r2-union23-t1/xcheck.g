# Cross-check pi_1: H_1 and low-index subgroup counts on independent presentations.
Counts := function(G) local L; L := LowIndexSubgroupsFpGroup(G, 5);
  return List([1..5], i -> Number(L, H -> Index(G, H) = i)); end;;
for pos in ["A", "B"] do
  Read(Concatenation("G_", pos, ".g"));
  iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
  Print(pos, " local-rel pres: H1 ", AbelianInvariants(G), " idx<=5 ", Counts(G),
        " simplified gens ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), " nrels ", Length(RelatorsOfFpGroup(S)), "\n");
od;
Read("G_B_sageraw.g");; G2 := G;;
Print("B sage raw ZvK pres: H1 ", AbelianInvariants(G2), " idx<=5 ", Counts(G2), "\n");
QUIT;
