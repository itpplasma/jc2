F := FreeGroup(2);;
a:=F.1;; b:=F.2;;
G := F/[a*b*a*b^-1*a^-1*b^-1];;
for n in [2,3,4,5,6,7] do
  L := LowIndexSubgroupsFpGroup(G, n);
  Print("B3 index=",n," count(incl G): ", Length(L), "\n");
od;
QUIT;
