F := FreeGroup("s1","s2");
s1 := F.1;; s2 := F.2;;
G := F / [ s1*s2*s1*s2^-1*s1^-1*s2^-1 ];
gens := GeneratorsOfGroup(G);; s1 := gens[1];; s2 := gens[2];;
L := LowIndexSubgroupsFpGroup(G, 9);
Print("num subgroups up to index 9: ", Length(L), "\n");
for H in L do
  ind := Index(G,H);
  if ind > 1 then
    rho := FactorCosetAction(G,H);
    s1p := Image(rho, s1);
    ct := CycleStructurePerm(s1p);
    Print("index=",ind," s1 cyclestruct=",ct,"\n");
  fi;
od;
QUIT;
