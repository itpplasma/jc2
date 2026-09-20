# bounded analysis of G from G_<name>.g; every result is appended to analysis_<name>.log as it is found
Read(Concatenation("G_", name, ".g"));;
out := Concatenation("analysis_", name, ".log");;
AppendTo(out, "AbelianInvariants ", AbelianInvariants(G), "\n");
li := LowIndexSubgroupsFpGroup(G, 5);;
AppendTo(out, "subgroup classes of index <= 5: ", Length(li), " (Z has 5)\n");
for Q in [ [ "S3", SymmetricGroup(3) ], [ "A4", AlternatingGroup(4) ], [ "S4", SymmetricGroup(4) ], [ "D10", DihedralGroup(10) ], [ "A5", AlternatingGroup(5) ], [ "SL23", SL(2,3) ] ] do
    AppendTo(out, Q[1], ": ", Length(GQuotients(G, Q[2])), " epimorphism classes\n");
od;
P := PresentationFpGroup(G);; TzGoGo(P);; Hp := FpGroupPresentation(P);;
AppendTo(out, "Tietze: ", Length(GeneratorsOfGroup(Hp)), " gens, rels ", RelatorsOfFpGroup(Hp), "\n");
AppendTo(out, "done\n");
