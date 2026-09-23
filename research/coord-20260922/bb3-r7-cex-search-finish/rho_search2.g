F := FreeGroup("a","b");;
a := F.1;; b := F.2;;
G := F / [ Comm(a,b) ];;
L := LowIndexSubgroupsFpGroup(G, 8);;
Print("total subgroups index<=8: ", Length(L), "\n");
counts := List([1..8], x -> 0);;
for H in L do
  ix := Index(G,H);
  if ix <= 8 then counts[ix] := counts[ix] + 1; fi;
od;
Print("counts by index 1..8: ", counts, "\n");
QUIT;
