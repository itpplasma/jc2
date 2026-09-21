SizeScreen([4000,24]);; Read("G_r2_test_37b.g");;
li := LowIndexSubgroupsFpGroup(G, 7);; Print("r2_test_37b: per index <= 7: ", List([1..7], j -> Number(li, s -> Index(G, s) = j)), "\n");;
for Q in [ ["S3", SymmetricGroup(3)], ["A4", AlternatingGroup(4)], ["S4", SymmetricGroup(4)], ["A5", AlternatingGroup(5)], ["PSL27", PSL(2,7)], ["D14", DihedralGroup(14)] ] do Print(" ", Q[1], ":", Length(GQuotients(G, Q[2]))); od; Print("\n"); QUIT;
