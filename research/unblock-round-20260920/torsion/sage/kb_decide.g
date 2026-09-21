# usage: gap -q -c 'names := [ "rigid_..." ];;' kb_decide.g : Tietze-simplify, build a confluent rewriting system if possible, test all commutators
SizeScreen([4000,24]);;
for name in names do
  Read(Concatenation("G_", name, "_full.g"));
  P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);; g := GeneratorsOfGroup(H);;
  if Length(g) = 1 then Print(name, ": Tietze -> 1 generator, ", Length(RelatorsOfFpGroup(H)), " relators -> Z\n"); continue; fi;
  iso := IsomorphismFpMonoid(H);; M := Range(iso);; kb := KnuthBendixRewritingSystem(M);; MakeConfluent(kb);;
  comms := List(Combinations([1..Length(g)], 2), c -> IsOne(ReducedForm(kb, UnderlyingElement(Image(iso, Comm(g[c[1]], g[c[2]]))))));
  if ForAll(comms, x -> x) then verdict := "ABELIAN (Z)"; else verdict := "NONABELIAN"; fi;
  Print(name, ": Tietze gens ", Length(g), "; confluent ", IsConfluent(kb), "; commutators trivial ", comms, " -> ", verdict, "\n");
od; QUIT;
