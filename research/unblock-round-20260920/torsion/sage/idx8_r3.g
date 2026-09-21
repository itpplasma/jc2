SizeScreen([4000,24]);;
for name in names do Read(Concatenation("G_", name, "_full.g")); li := LowIndexSubgroupsFpGroup(G, 8);; Print(name, ": per index <= 8: ", List([1..8], j -> Number(li, s -> Index(G, s) = j)), "\n"); od; QUIT;
