SizeScreen([4000,24]);;
for name in [ "rigid_3_7_11_04", "rigid_3_7_11_13", "rigid_3_7_11_31" ] do
  Read(Concatenation("G_", name, "_full.g"));
  P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);; H := FpGroupPresentation(P);; g := GeneratorsOfGroup(H);;
  Print(name, ": quotients A7 ", Length(GQuotients(H, AlternatingGroup(7))), " PSL(2,13) ", Length(GQuotients(H, PSL(2,13))), " PSL(3,3) ", Length(GQuotients(H, PSL(3,3))), " A8 ", Length(GQuotients(H, AlternatingGroup(8))), "\n");
  li := LowIndexSubgroupsFpGroup(H, 10);; Print("   per index <= 10: ", List([1..10], j -> Number(li, s -> Index(H, s) = j)), "\n");
od; QUIT;
