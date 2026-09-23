SizeScreen([4000,24]);;
for name in [ "rigid_3_8_11_14", "rigid_3_8_11_41" ] do
  Read(Concatenation("G_", name, "_full.g"));
  li := LowIndexSubgroupsFpGroup(G, 7);; Print(name, ": per index <= 7: ", List([1..7], j -> Number(li, s -> Index(G, s) = j)), "  quotients:");
  for Q in [ ["S3", SymmetricGroup(3)], ["A4", AlternatingGroup(4)], ["S4", SymmetricGroup(4)], ["A5", AlternatingGroup(5)], ["SL23", SL(2,3)], ["S5", SymmetricGroup(5)], ["PSL27", PSL(2,7)] ] do Print(" ", Q[1], ":", Length(GQuotients(G, Q[2]))); od; Print("\n");
od;
B := FreeGroup(3);; B4 := B / [B.1*B.2*B.1*(B.2*B.1*B.2)^-1, B.2*B.3*B.2*(B.3*B.2*B.3)^-1, Comm(B.1,B.3)];;
li := LowIndexSubgroupsFpGroup(B4, 7);; Print("B_4: per index <= 7: ", List([1..7], j -> Number(li, s -> Index(B4, s) = j)), "  quotients:");
for Q in [ ["S3", SymmetricGroup(3)], ["A4", AlternatingGroup(4)], ["S4", SymmetricGroup(4)], ["A5", AlternatingGroup(5)], ["SL23", SL(2,3)], ["S5", SymmetricGroup(5)], ["PSL27", PSL(2,7)] ] do Print(" ", Q[1], ":", Length(GQuotients(B4, Q[2]))); od; Print("\n"); QUIT;
