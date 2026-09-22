# usage: gap -q -c 'KIND:="gen";' check_G.g   Oracle on the ZvK presentation G_<KIND>.g.
Read(Concatenation("G_", KIND, ".g"));
Print("H1 = ", AbelianInvariants(G), "\n");
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
Print("simplified: gens ", Length(GeneratorsOfGroup(S)), " rels ", RelatorsOfFpGroup(S), "\n");
L := LowIndexSubgroupsFpGroup(S, 6);;
Print("#conj classes of subgroups idx 1..6: ", List([1..6], i -> Number(L, H -> Index(S, H) = i)), "\n");
Print("fibre meridians -> ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), " comp ", comp, "\n");
QUIT;
