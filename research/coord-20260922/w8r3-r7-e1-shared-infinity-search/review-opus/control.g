# positive control on the oracle presentation + comparison with Z x B_3
Print("abelian invariants: ", AbelianInvariants(G), "\n");
m1 := Filtered([1..4], i -> lab[i] = 1);; m0 := Filtered([1..4], i -> lab[i] = 0);;
rels := RelatorsOfFpGroup(G);; fg := FreeGeneratorsOfFpGroup(G);;
Ok := function(im) return ForAll(rels, r -> MappedWord(r, fg, im) = ()); end;;
for mu in [3, 4] do
  T := List(Combinations([1..mu], 2), c -> (c[1], c[2]));; cnt := 0;;
  for a in T do for b in T do
    im := [(), (), (), ()]; im[m0[1]] := a; im[m0[2]] := b;
    if IsTransitive(Group(im), [1..mu]) and Ok(im) then cnt := cnt + 1; fi;
  od; od;
  Print("positive control mu=", mu, ": Gamma1 -> (), Gamma0 -> transpositions, transitive: ", cnt, "\n");
od;
F := FreeGroup(3);; a := F.1;; b := F.2;; c := F.3;;
ZB := F / [Comm(a, b), Comm(a, c), b*c*b*(c*b*c)^-1];;
Print("low-index(<=6) counts: oracle ", Length(LowIndexSubgroupsFpGroup(G, 6)),
      "  ZxB3 ", Length(LowIndexSubgroupsFpGroup(ZB, 6)), "\n");
Print("low-index(<=7) counts: oracle ", Length(LowIndexSubgroupsFpGroup(G, 7)),
      "  ZxB3 ", Length(LowIndexSubgroupsFpGroup(ZB, 7)), "\n");
H := SimplifiedFpGroup(G);;
Print("simplified relators: ", RelatorsOfFpGroup(H), "\n");
