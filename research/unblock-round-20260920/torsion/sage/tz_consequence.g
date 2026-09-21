# For each tree (Sergiescu) relator w of B_6 in the generators f1..f5 of the (5,6) group G: form the presentation with the 9 relators of G
# plus w, run Tietze simplification, and report whether w was eliminated while the 9 original relators survive unchanged (then w is a consequence).
SizeScreen([4000,24]);; Read("G_e6_dual_56_full.g");;
P0 := PresentationFpGroup(G);; TzOptions(P0).printLevel := 0;; TzGoGo(P0);; H := FpGroupPresentation(P0);; F := FreeGroupOfFpGroup(H);; g := GeneratorsOfGroup(F);;
R9 := List(RelatorsOfFpGroup(H), r -> r);;
f1 := g[1];; f2 := g[2];; f3 := g[3];; f4 := g[4];; f5 := g[5];;
br := function(a, b) return a*b*a*(b*a*b)^-1; end;;
tree := [ ["br12", br(f1,f2)], ["br13", br(f1,f3)], ["br23", br(f2,f3)], ["br34", br(f3,f4)], ["br35", br(f3,f5)], ["br45", br(f4,f5)],
  ["c14", Comm(f1,f4)], ["c15", Comm(f1,f5)], ["c24", Comm(f2,f4)], ["c25", Comm(f2,f5)],
  ["star1", f1*f2*f3*f1*(f2*f3*f1*f2)^-1], ["star4", f3*f4*f5*f3*(f4*f5*f3*f4)^-1] ];;
norm := function(r) local c; c := CyclicallyReducedWord(r); return Minimum(c, c^-1); end;;
S9 := Set(List(R9, norm));;
for t in tree do
  P := PresentationFpGroup(F / Concatenation(R9, [t[2]]));; TzOptions(P).printLevel := 0;;
  TzSearch(P);; TzSearchEqual(P);; TzGoGo(P);;
  rem := Set(List(RelatorsOfFpGroup(FpGroupPresentation(P)), norm));;
  Print(t[1], ": relators after Tietze ", Length(rem), "; equals original 9: ", rem = S9, "; tree relator present: ", norm(t[2]) in rem, "\n");
od; QUIT;
