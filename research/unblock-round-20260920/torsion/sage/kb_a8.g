SizeScreen([4000,24]);; Read("G_rigid_3_7_11_04_full.g");;
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);; g := GeneratorsOfGroup(H);;
iso := IsomorphismFpMonoid(H);; M := Range(iso);; kb := KnuthBendixRewritingSystem(M);; MakeConfluent(kb);; Print("confluent ", IsConfluent(kb), "\n");;
Print("commutator trivial: ", IsOne(ReducedForm(kb, UnderlyingElement(Image(iso, Comm(g[1], g[2]))))), "\n");; QUIT;
