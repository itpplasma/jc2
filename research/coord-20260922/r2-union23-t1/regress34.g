# Regression on unions-realize (3,4) E6 u E6 group: meridian centrality test in all
# transitive quotients of index <= 5 (the central-meridian lemma must not fire spuriously).
Read("../unions-realize/G_e6.g");
L := LowIndexSubgroupsFpGroup(G, 5);;
res := List([1..6], i -> ForAll(L, H -> ForAll(GeneratorsOfGroup(G), g -> Image(FactorCosetAction(G, H), Comm(G.(i), g)) = ())));;
Print("(3,4) E6uE6 comp ", comp, " H1 ", AbelianInvariants(G), " fibre meridian central in all idx<=5 quotients: ", res, "\n");
QUIT;
