Read("presentation_410_e5.g");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 2);;
Print("index<=2 classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
QUIT;
