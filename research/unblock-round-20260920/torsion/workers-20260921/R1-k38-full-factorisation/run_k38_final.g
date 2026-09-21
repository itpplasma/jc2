# run_k38_final.g -- (iv): coset enumeration of <K_1, K_2> in G at explicit limits 2*10^6 (and 10^7 as a cap check),
# then the low-index transitivity test (evidence beyond the terminating enumeration).  Run from data/.
Read("../gap_checks.g");
idx := DirectWords("K38n_data.g", 3, 2000000);
Print("[final] DirectWords limit 2*10^6 -> index ", idx, "\n");
idx := DirectWords("K38n_data.g", 3, 10000000);
Print("[final] DirectWords limit 10^7 -> index ", idx, "\n");
Read("K38n_data.g");; F := FreeGroup(n);; gF := GeneratorsOfGroup(F);; G := F / List(rels, r -> Wd(F, r));;
hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G));;
ws := [[2],[3],[3],[-2,-3,-2,1,2,3,2]];;  gens := List(ws, w -> Image(hom, Wd(F, w)));;
H := Subgroup(G, gens);;
Print("[final] GAP Index(G, <K_1,K_2>) (default enumerator): ", Index(G, H), "\n");
Print("[final] K_1 = <", ws{[3,4]}, ">, K_2 = <", ws{[1,2]}, ">; g_3 in K_1 and in K_2 (free group): ", gF[3] in Subgroup(F, List(ws{[3,4]}, w -> Wd(F,w))), " ", gF[3] in Subgroup(F, List(ws{[1,2]}, w -> Wd(F,w))), "\n");
for maxidx in [8, 10] do
  t0 := Runtime();
  L := LowIndexSubgroupsFpGroup(G, maxidx);; acts := List(Filtered(L, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));;
  trans := List(acts, a -> IsTransitive(Group(Concatenation([()], List(gens, w -> Image(a, w)))), [1..NrMovedPoints(Image(a))]));
  Print("[final] low-index <= ", maxidx, ": ", Length(L), " classes, counts by index ", List([1..maxidx], i -> Number(L, U -> Index(G, U) = i)),
        "; <K_1,K_2> transitive in all ", Length(acts), " nontrivial transitive actions: ", ForAll(trans, x -> x), " (", Runtime() - t0, " ms)\n");
od;
QUIT;
