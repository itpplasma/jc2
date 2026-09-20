Read(Concatenation("G_", name, ".g"));;
out := Concatenation("smallq_", name, ".log");;
for Q in [ [ "PSL27", PSL(2,7) ], [ "PGL27", PGL(2,7) ], [ "PSL211", PSL(2,11) ], [ "PSL213", PSL(2,13) ], [ "SL23", SL(2,3) ], [ "GL23", GL(2,3) ], [ "A6", AlternatingGroup(6) ], [ "PSL28", PSL(2,8) ] ] do
    AppendTo(out, Q[1], ": ", Length(GQuotients(G, Q[2])), " epimorphism classes\n");
od;
cnt := 0;;
for n in [6..48] do for k in [1..NumberSmallGroups(n)] do Q := SmallGroup(n, k);
    if not IsAbelian(Q) and Length(GQuotients(G, Q)) > 0 then cnt := cnt + 1; AppendTo(out, "nonabelian quotient ", StructureDescription(Q), "\n"); fi; od; od;
AppendTo(out, "nonabelian quotients of order <= 48: ", cnt, "\ndone\n");
