Read("presentation.g");
Print("start simplify\n");
t0 := Runtime();
iso := IsomorphismSimplifiedFpGroup(G);
G2 := Image(iso);
Print("simplify time ms: ", Runtime()-t0, "\n");
Print("G2 gens: ", Length(GeneratorsOfGroup(G2)), " rels: ", Length(RelatorsOfFpGroup(G2)), "\n");
for r in RelatorsOfFpGroup(G2) do Print(Length(r), " "); od;
Print("\n");
