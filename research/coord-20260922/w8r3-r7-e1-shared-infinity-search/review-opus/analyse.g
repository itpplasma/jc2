# usage: Read("Gk.g"); Read("analyse.g");
Print("abelian invariants: ", AbelianInvariants(G), "\n");
gens := GeneratorsOfGroup(G);;
m1 := Filtered([1..4], i -> lab[i] = 1);; m0 := Filtered([1..4], i -> lab[i] = 0);;
H := SimplifiedFpGroup(G);;
Print("simplified: ", Length(GeneratorsOfGroup(H)), " gens, relators ", RelatorsOfFpGroup(H), "\n");
# finite-rep test of centrality of the Gamma_1 meridian: every transitive perm rep of degree <= 6
L := LowIndexSubgroupsFpGroup(G, 6);;
bad := 0;; nc := 0;;
for U in L do
  hom := FactorCosetAction(G, U);; img := List(gens, g -> Image(hom, g));;
  for i in m1 do for j in [1..4] do
    if img[i]*img[j] <> img[j]*img[i] then bad := bad + 1; fi; od; od;
  nc := nc + 1;
od;
Print("transitive reps (index<=6): ", nc, "   non-commuting (Gamma1-meridian, generator) pairs: ", bad, "\n");
# decisive: all generators -> transpositions, transitive, mu = 3..7
for mu in [3..7] do
  T := Filtered(List(Combinations([1..mu], 2), c -> (c[1], c[2])), IsPerm);;
  rels := RelatorsOfFpGroup(G);; cnt := 0;;
  for a in T do for b in T do for c in T do for d in T do
    im := [a, b, c, d];
    if IsTransitive(Group(im), [1..mu]) and ForAll(rels, r -> MappedWord(r, FreeGeneratorsOfFpGroup(G), im) = ()) then
      cnt := cnt + 1; fi;
  od; od; od; od;
  Print("mu=", mu, " admissible transitive transposition tuples: ", cnt, "\n");
od;
