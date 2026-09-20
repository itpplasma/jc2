SizeScreen([4000,24]);; Read(Concatenation("G_", name, ".g"));;
li := LowIndexSubgroupsFpGroup(G, k);; Print(name, ": per index ", List([1..k], j -> Number(li, s -> Index(G, s) = j)), "\n");
for Q in [ ["S3", SymmetricGroup(3)], ["A4", AlternatingGroup(4)], ["S4", SymmetricGroup(4)], ["A5", AlternatingGroup(5)], ["S5", SymmetricGroup(5)] ] do Print("  ", Q[1], ": ", Length(GQuotients(G, Q[2])), "\n"); od; QUIT;
