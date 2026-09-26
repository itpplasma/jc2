# deg_y 2 distinct disc roots 1
f := FreeGroup(2);;
rels := [f.1^-1*f.2^-1*f.1*f.1^-1*f.1^-1*f.2*f.1*f.1^-1*f.2*f.1*f.1^-1*f.2^-1*f.1*f.1*f.1^-1*f.2*f.1*f.1^-1,
 f.1^-1*f.2^-1*f.1*f.1*f.1^-1*f.2*f.1*f.2^-1];;
G := f/rels;; P := PresentationFpGroup(G);; TzGoGo(P);; H := FpGroupPresentation(P);;
Print("abinv ", AbelianInvariants(G), " ngens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), "\n");
Print("LIprofile ", List([1..5], n -> Length(LowIndexSubgroupsFpGroup(G, n))), "\n");
