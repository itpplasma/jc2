Read("presentation.g");
for k in [2,3,4,5,6] do
  t0 := Runtime();
  subs := LowIndexSubgroupsFpGroup(G, k);
  Print("index<=", k, ": count=", Length(subs), " time_ms=", Runtime()-t0, "\n");
od;
