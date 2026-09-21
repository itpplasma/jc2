# fold_action_test.g -- in every transitive action of G of degree <= LIDX: images of the meridians, orbits of the
# image of the chain configuration H_badthru (= tube-whiskered bad groups, Theorem 2) and of H_all.
if not IsBound(LIDX) then LIDX := 5; fi;
Read(DATAFILE);
Print("== ", DATAFILE, " action test\n");
L := LowIndexSubgroupsFpGroup(G, LIDX);;
for S in Filtered(L, S -> IndexInWholeGroup(S) > 1) do
    a := FactorCosetAction(G, S);; deg := IndexInWholeGroup(S);;
    Print("   degree ", deg, ": meridian images ", List(gens, g -> Image(a, g)), "\n");
    Hb := Group(List(H_badthru, w -> Image(a, imG(w))));; Ha := Group(List(H_all, w -> Image(a, imG(w))));;
    Print("      orbits of im(H_badthru): ", Orbits(Hb, [1..deg]), "  |im| = ", Size(Hb), ";  orbits of im(H_all): ", Orbits(Ha, [1..deg]), "  |im| = ", Size(Ha), "\n");
od;
