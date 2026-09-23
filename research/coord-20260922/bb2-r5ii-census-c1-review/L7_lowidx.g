F := FreeGroup(2);;
gens := GeneratorsOfGroup(F);;
rels := [gens[2]*gens[1]*gens[2]*gens[1]*gens[2]^-1*gens[1]^-1*gens[2]^-1*gens[1]^-1*gens[2]^-1*gens[1],gens[2]*gens[1]*gens[2]*gens[1]^-1*gens[1]^-1*gens[2]^-1*gens[1]*gens[2]*gens[1]*gens[1]*gens[2]^-1*gens[1]^-1*gens[2]^-1*gens[1]*gens[2]^-1*gens[1]^-1,gens[2]*gens[1]*gens[2]*gens[2]*gens[1]*gens[2]*gens[1]^-1*gens[1]^-1*gens[2]^-1*gens[2]^-1*gens[1]^-1*gens[2]*gens[1]^-1*gens[2]^-1*gens[1]^-1*gens[2]];;
G := F/rels;;
Print("L7 low-index up to 6: ");;
lows := LowIndexSubgroupsFpGroup(G, 6);;
Print(List(lows, H -> Index(G,H)), "\n");
Print("L7 AbelianInvariants: ", AbelianInvariants(G), "\n");
QUIT;