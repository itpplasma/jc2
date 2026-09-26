Read("presentation_410_e5.g");
for k in [2,3,4,5,6,7,8] do
  start := Runtime();
  subs := LowIndexSubgroupsFpGroup(G, k);;
  Print("index<=", k, " classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
od;
QUIT;
