F := FreeGroup(2);;
for pq in [[2,3],[2,5],[2,7],[3,4],[3,5],[3,7],[4,5]] do
  G := F / [F.1^pq[1] * F.2^(-pq[2])];;
  Print("T(", pq[1], ",", pq[2], ") subgroup classes of index <= 6: ", Length(LowIndexSubgroupsFpGroup(G, 6)), "\n");
od; QUIT;
