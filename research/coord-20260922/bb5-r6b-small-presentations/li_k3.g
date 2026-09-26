Read("presentation_410_e5.g");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 3);;
Print("index<=3 classes=", Length(subs), " time_ms=", Runtime()-start, "\n");
QUIT;
