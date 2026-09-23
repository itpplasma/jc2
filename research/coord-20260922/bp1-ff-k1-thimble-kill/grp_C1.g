Read("C1.g"); H := SimplifiedFpGroup(G); Print(RelatorsOfFpGroup(H), "\n");
Print(List(LowIndexSubgroupsFpGroup(H, 8), x -> [Index(H,x), StructureDescription(Image(FactorCosetAction(H,x)))]), "\n");
QUIT;
