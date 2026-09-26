Read("presentation.g");
Print("loaded\n");
t0 := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 2);
Print("index<=2: count=", Length(subs), " time_ms=", Runtime()-t0, "\n");
