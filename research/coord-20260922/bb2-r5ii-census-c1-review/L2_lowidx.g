F := FreeGroup(1);;
gens := GeneratorsOfGroup(F);;
rels := [];;
G := F/rels;;
Print("L2 low-index up to 6: ");;
lows := LowIndexSubgroupsFpGroup(G, 6);;
Print(List(lows, H -> Index(G,H)), "\n");
Print("L2 AbelianInvariants: ", AbelianInvariants(G), "\n");
QUIT;