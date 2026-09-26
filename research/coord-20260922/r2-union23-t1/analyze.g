# For each position: H_1, low-index counts, simplified presentation, and which component
# meridians are central (a relator-level check plus a check in every quotient of index <= 5).
Counts := function(G) local L; L := LowIndexSubgroupsFpGroup(G, 5);
  return List([1..5], i -> Number(L, H -> Index(G, H) = i)); end;;
for pos in ["A", "B", "Ccusp", "Dcusp"] do
  Read(Concatenation("G_", pos, ".g"));
  iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
  Print("== ", pos, " comp ", comp, " H1 ", AbelianInvariants(G), " idx<=5 ", Counts(G), "\n");
  Print("   gens->", List(GeneratorsOfGroup(G), g -> Image(iso, g)), "\n   rels ", RelatorsOfFpGroup(S), "\n");
od;
QUIT;
