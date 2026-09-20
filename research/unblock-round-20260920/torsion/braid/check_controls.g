Read("G_cusp23.g");; Print("cusp: AbelianInvariants ", AbelianInvariants(G), "\n");;
Print("cusp: |G/<<g1^2>>| = ", Size(F/Concatenation(rels,[g1^2])), "  |G/<<g1^3>>| = ", Size(F/Concatenation(rels,[g1^3])), "  |G/<<g1^4>>| = ", Size(F/Concatenation(rels,[g1^4])), "\n");;
Print("cusp: low-index subgroups up to 4: ", List(LowIndexSubgroupsFpGroup(G,4), Index), "\n");;
Read("G_node23.g");; Print("node: AbelianInvariants ", AbelianInvariants(G), "\n");;
Print("node: |G/<<g1^5>>| = ", Size(F/Concatenation(rels,[g1^5])), "  low-index up to 4: ", List(LowIndexSubgroupsFpGroup(G,4), Index), "\n");;
QUIT;
