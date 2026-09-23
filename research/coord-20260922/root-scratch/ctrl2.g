Read("G_cusp23.g");; Print("cusp: AbelianInvariants ", AbelianInvariants(G), "; |G/<<g1^2>>| = ", Size(F/Concatenation(rels,[g1^2])), "; |G/<<g1^3>>| = ", Size(F/Concatenation(rels,[g1^3])), "\n");;
Read("G_node23.g");; Print("node: AbelianInvariants ", AbelianInvariants(G), "; |G/<<g1^5>>| = ", Size(F/Concatenation(rels,[g1^5])), "; #low-index<=4 = ", Length(LowIndexSubgroupsFpGroup(G,4)), "\n");;
QUIT;
