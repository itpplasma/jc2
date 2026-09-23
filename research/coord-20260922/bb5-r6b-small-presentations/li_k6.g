Read("presentation_410_e5.g");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 6);;
Print("index<=6 classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
QUIT;
