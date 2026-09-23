F := FreeGroup("s1","s2");
s1 := F.1;; s2 := F.2;;
G := F / [ s1*s2*s1*s2^-1*s1^-1*s2^-1 ];
gens := GeneratorsOfGroup(G);; s1:=gens[1];; s2:=gens[2];;
L := LowIndexSubgroupsFpGroup(G, 6);
H := L[Length(L)];; # pick some subgroup
Print("index=",Index(G,H),"\n");
iso := IsomorphismFpGroup(H);
Hp := Image(iso);
Print("Hp generators: ", Length(GeneratorsOfGroup(Hp)),"\n");
Print("preimages test: ", PreImagesRepresentative(iso, GeneratorsOfGroup(Hp)[1]),"\n");
QUIT;
