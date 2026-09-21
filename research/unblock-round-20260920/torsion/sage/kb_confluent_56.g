SizeScreen([4000,24]);; Read("G_e6_dual_56_full.g");;
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);; g := GeneratorsOfGroup(H);;
iso := IsomorphismFpMonoid(H);; M := Range(iso);; kb := KnuthBendixRewritingSystem(M);; MakeConfluent(kb);; Print("confluent: ", IsConfluent(kb), "\n");;
f1 := g[1];; f2 := g[2];; f3 := g[3];; f4 := g[4];; f5 := g[5];; br := function(a, b) return a*b*a*(b*a*b)^-1; end;;
tree := [ br(f1,f2), br(f1,f3), br(f2,f3), br(f3,f4), br(f3,f5), br(f4,f5), Comm(f1,f4), Comm(f1,f5), Comm(f2,f4), Comm(f2,f5), f1*f2*f3*f1*(f2*f3*f1*f2)^-1, f3*f4*f5*f3*(f4*f5*f3*f4)^-1 ];;
for w in tree do Print(IsOne(ReducedForm(kb, UnderlyingElement(Image(iso, w)))), " "); od; Print("\n"); QUIT;
