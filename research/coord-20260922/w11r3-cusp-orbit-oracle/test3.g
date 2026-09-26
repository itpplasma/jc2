F := FreeGroup("s1","s2");
s1 := F.1;; s2 := F.2;;
G := F / [ s1*s2*s1*s2^-1*s1^-1*s2^-1 ];
gens := GeneratorsOfGroup(G);; s1:=gens[1];; s2:=gens[2];;
L := LowIndexSubgroupsFpGroup(G, 6);
H := L[Length(L)];;
Print("index=",Index(G,H),"\n");
T := RightTransversal(G,H);
Print("transversal length ", Length(T),"\n");
rho := FactorCosetAction(G,H);
s1p := Image(rho,s1);
Print("s1p=",s1p," cycles=",Cycles(s1p,[1..Length(T)]),"\n");
# check correspondence: does right mult of T[i] by s1, reduced mod H, match point action?
for i in [1..Length(T)] do
  g := T[i];
  j := PositionCanonical(T, g*s1);
  Print(i,"->",j," (perm gives ",i^s1p,")\n");
od;
QUIT;
