SizeScreen([4000,24]);;
for name in [ "rigid_3_5_11_12", "rigid_3_7_2_4", "rigid_3_7_11_04", "rigid_3_7_11_13", "rigid_3_7_11_22", "rigid_3_7_11_31" ] do
  Read(Concatenation("G_", name, "_full.g"));
  P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);;
  Print(name, ": Tietze gens ", Length(GeneratorsOfGroup(H)), " rels ", Length(RelatorsOfFpGroup(H)));
  if Length(GeneratorsOfGroup(H)) = 1 and Length(RelatorsOfFpGroup(H)) = 0 then Print(" -> Z\n");
  else li := LowIndexSubgroupsFpGroup(G, 8); Print("; per index <= 8: ", List([1..8], j -> Number(li, s -> Index(G, s) = j)), "; relators: ", RelatorsOfFpGroup(H), "\n"); fi;
od; QUIT;
