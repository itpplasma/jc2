F := FreeGroup(3);;
gens := GeneratorsOfGroup(F);;
rels := [gens[2]^-1*gens[1]^-1*gens[3]*gens[1]*gens[2]*gens[3]*gens[1]*gens[2]^-1*gens[1]^-1*gens[3]^-1,gens[1]*gens[2]*gens[3]*gens[1]^-1*gens[3]^-1*gens[2]^-1*gens[1]^-1*gens[3]^-1*gens[2]*gens[3],gens[3]*gens[2]*gens[3]*gens[2]*gens[3]*gens[2]^-1*gens[3]^-1*gens[2]^-1*gens[3]^-1*gens[2]^-1];;
G := F/rels;;
Print("L5 low-index up to 6: ");;
lows := LowIndexSubgroupsFpGroup(G, 6);;
Print(List(lows, H -> Index(G,H)), "\n");
Print("L5 AbelianInvariants: ", AbelianInvariants(G), "\n");
QUIT;