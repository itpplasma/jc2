SizeScreen([4000,24]);; Read("G_e6_dual_56_full.g");;
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);; g := GeneratorsOfGroup(H);;
f1 := g[1];; f2 := g[2];; f3 := g[3];; f4 := g[4];; f5 := g[5];;
br := function(a, b) return a*b*a*(b*a*b)^-1; end;;
rels := [ ["br12", br(f1,f2)], ["br13", br(f1,f3)], ["br23", br(f2,f3)], ["br34", br(f3,f4)], ["br35", br(f3,f5)], ["br45", br(f4,f5)],
  ["c14", Comm(f1,f4)], ["c15", Comm(f1,f5)], ["c24", Comm(f2,f4)], ["c25", Comm(f2,f5)],
  ["star1", f1*f2*f3*f1*(f2*f3*f1*f2)^-1], ["star4", f3*f4*f5*f3*(f4*f5*f3*f4)^-1] ];;
for r in rels do Print(r[1], ": IsOne = ", IsOne(r[2]), "\n"); od; QUIT;
