SizeScreen([4000,24]);; Read("G_cuspA4_35.g");;
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);;
Print("Tietze: gens ", Length(GeneratorsOfGroup(H)), " relators ", RelatorsOfFpGroup(H), "\n");;
li := LowIndexSubgroupsFpGroup(G, 7);; Print("per index <= 7: ", List([1..7], j -> Number(li, s -> Index(G, s) = j)), "\n");;
for Q in [ ["S3", SymmetricGroup(3)], ["A4", AlternatingGroup(4)], ["S4", SymmetricGroup(4)], ["A5", AlternatingGroup(5)], ["S5", SymmetricGroup(5)], ["PSL27", PSL(2,7)] ] do Print("  ", Q[1], ": ", Length(GQuotients(G, Q[2])), "\n"); od;
Print("centre trivial in the abelianization-free quotient? derived subgroup index: ", Index(G, DerivedSubgroup(G)), "\n");; QUIT;
