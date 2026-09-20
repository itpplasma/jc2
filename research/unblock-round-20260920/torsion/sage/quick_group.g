Read(Concatenation("G_", name, ".g"));
Print("AbelianInvariants ", AbelianInvariants(G), "\n");
S := SimplifiedFpGroup(G);;
Print("simplified: ", Length(GeneratorsOfGroup(S)), " gens, rels ", RelatorsOfFpGroup(S), "\n");
for Q in [ [ "S3", SymmetricGroup(3) ], [ "A4", AlternatingGroup(4) ], [ "S4", SymmetricGroup(4) ], [ "D10", DihedralGroup(10) ], [ "D14", DihedralGroup(14) ], [ "A5", AlternatingGroup(5) ], [ "SL23", SL(2,3) ], [ "GL23", GL(2,3) ], [ "PSL27", PSL(2,7) ] ] do
    Print(Q[1], ": ", Length(GQuotients(G, Q[2])), " epimorphism classes\n");
od;
