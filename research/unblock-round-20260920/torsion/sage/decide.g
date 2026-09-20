# bounded decision aids for G from G_<name>.g: Tietze simplification, low-index count to 8, finite nonabelian quotients
Read(Concatenation("G_", name, ".g"));;
out := Concatenation("decide_", name, ".log");;
P := PresentationFpGroup(G);; TzGoGo(P);; Hp := FpGroupPresentation(P);;
AppendTo(out, "Tietze: ", Length(GeneratorsOfGroup(Hp)), " gens, rels ", RelatorsOfFpGroup(Hp), "\n");
li := LowIndexSubgroupsFpGroup(G, 8);;
AppendTo(out, "subgroup classes of index <= 8: ", Length(li), " (Z has 8)\n");
for Q in [ [ "S5", SymmetricGroup(5) ], [ "PSL27", PSL(2,7) ], [ "PSL28", PSL(2,8) ], [ "A6", AlternatingGroup(6) ], [ "PSL211", PSL(2,11) ], [ "S6", SymmetricGroup(6) ] ] do
    AppendTo(out, Q[1], ": ", Length(GQuotients(G, Q[2])), " epimorphism classes\n");
od;
cnt := 0;;
for n in [6..80] do
    for k in [1..NumberSmallGroups(n)] do
        Q := SmallGroup(n, k);
        if not IsAbelian(Q) and Length(GQuotients(G, Q)) > 0 then cnt := cnt + 1; AppendTo(out, "nonabelian quotient SmallGroup(", n, ",", k, ") ", StructureDescription(Q), "\n"); fi;
    od;
od;
AppendTo(out, "nonabelian small quotients found: ", cnt, "\ndone\n");
