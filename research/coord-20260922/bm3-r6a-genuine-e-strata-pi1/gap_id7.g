F := FreeGroup("x1","x2");
x1:=F.1;; x2:=F.2;;
rels := [ x1^2*x2^-3*x1, x2*x1^-1*x2^-1*x1^-1*x2*x1 ];
G := F / rels;
G := SimplifiedFpGroup(G);
Print("gens: ", GeneratorsOfGroup(G), "\n");
Print("rels: ", RelatorsOfFpGroup(G), "\n");
Print("abinv: ", AbelianInvariants(G), "\n");
# compare with B_3 = <a,b|aba=bab>
B3 := F / [ x1*x2*x1*x2^-1*x1^-1*x2^-1 ];
Print("B3 low-index-3 count: ", Length(LowIndexSubgroupsFpGroup(B3,3)), "\n");
Print("G low-index-3 count: ", Length(LowIndexSubgroupsFpGroup(G,3)), "\n");
Print("B3 low-index-5 count: ", Length(LowIndexSubgroupsFpGroup(B3,5)), "\n");
Print("G low-index-5 count: ", Length(LowIndexSubgroupsFpGroup(G,5)), "\n");
