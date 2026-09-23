Read("presentation_410_e5.g");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 4);;
Print("index<=4 classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
QUIT;
