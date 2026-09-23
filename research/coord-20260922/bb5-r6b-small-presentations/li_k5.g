Read("presentation_410_e5.g");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 5);;
Print("index<=5 classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
QUIT;
