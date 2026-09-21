SizeScreen([4000,24]);;
for name in [ "rigid_4_7_111_023", "rigid_4_7_111_033" ] do
  Read(Concatenation("G_", name, "_full.g")); li := LowIndexSubgroupsFpGroup(G, 8);;
  Print(name, ": per index <= 8: ", List([1..8], j -> Number(li, s -> Index(G, s) = j)), " quotients:");
  for Q in [ ["S3", SymmetricGroup(3)], ["D14", DihedralGroup(14)], ["F21", TransitiveGroup(7,3)], ["PSL27", PSL(2,7)], ["A5", AlternatingGroup(5)], ["S4", SymmetricGroup(4)] ] do Print(" ", Q[1], ":", Length(GQuotients(G, Q[2]))); od; Print("\n");
od;
F := FreeGroup(2);; T27 := F / [F.1^2 * F.2^-7];; li := LowIndexSubgroupsFpGroup(T27, 8);; Print("T(2,7): per index <= 8: ", List([1..8], j -> Number(li, s -> Index(T27, s) = j)), "\n"); QUIT;
