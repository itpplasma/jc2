SizeScreen([4000,24]);; Read("G_e6_dual_56_full.g");;
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; TzPrint(P);;
H := FpGroupPresentation(P);; Print("gens ", Length(GeneratorsOfGroup(H)), " rels ", Length(RelatorsOfFpGroup(H)), "\n");;
Print(RelatorsOfFpGroup(H), "\n"); QUIT;
