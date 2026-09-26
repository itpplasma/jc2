Read("G_r2r5.g");
Print("Trying LowIndexSubgroupsFpGroup up to index 8...\n");
L := LowIndexSubgroupsFpGroup(G, 8);;
Print("num subgroups up to index 8: ", Length(L), "\n");
for H in L do
  Print("index ", Index(G,H), " normal:", IsNormal(G,H), "\n");
od;
quit;
