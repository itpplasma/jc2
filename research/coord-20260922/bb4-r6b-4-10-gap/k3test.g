Read("presentation.g");
t0 := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 3);
Print("index<=3: count=", Length(subs), " time_ms=", Runtime()-t0, "\n");
