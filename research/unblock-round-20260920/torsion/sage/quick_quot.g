Read(Concatenation("G_", name, ".g"));;
out := Concatenation("quot_", name, ".log");;
for Q in [ [ "S3", SymmetricGroup(3) ], [ "A4", AlternatingGroup(4) ], [ "S4", SymmetricGroup(4) ], [ "A5", AlternatingGroup(5) ], [ "S5", SymmetricGroup(5) ], [ "S6", SymmetricGroup(6) ], [ "S7", SymmetricGroup(7) ] ] do
    AppendTo(out, Q[1], ": ", Length(GQuotients(G, Q[2])), " epimorphism classes\n");
od;
AppendTo(out, "done\n");
