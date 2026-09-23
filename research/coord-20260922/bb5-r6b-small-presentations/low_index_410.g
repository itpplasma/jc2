Read("presentation_410_e5.g");
Print("presentation loaded, ngens=", RankOfFreeGroup(F), " nrels=", Length(rels), "\n");
start := Runtime();
subs := LowIndexSubgroupsFpGroup(G, 10);;
Print("time ms: ", Runtime()-start, "\n");
Print("number of classes up to index 10: ", Length(subs), "\n");
QUIT;
