F := FreeGroup("x1","x2");; x1:=F.1;; x2:=F.2;;
G := F/[x1^-1*x2^-2*x1*x2^2*x1*x2^-1, x2^-2*x1*x2*x1^-1*x2*x1*x2^-1];;
L := LowIndexSubgroupsFpGroup(G, 12);;
Print("n subgroups idx<=12: ", Length(L), "\n");
for H in L do
  n := Index(G,H);
  if n>1 then
    hom := FactorCosetAction(G,H);
    Print(n, " ", List(GeneratorsOfGroup(G), g->CycleStructurePerm(Image(hom,g))), " |Im|=", Size(Image(hom)), "\n");
  fi;
od;
QUIT;
