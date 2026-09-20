Read(Concatenation("G_", name, ".g"));;
out := Concatenation("tietze_", name, ".log");;
P := PresentationFpGroup(G);; TzOptions(P).loopLimit := 5000;; TzOptions(P).eliminationsLimit := 1000;; TzOptions(P).lengthLimit := 100000;;
for i in [1..6] do TzGoGo(P); TzSearch(P); TzSearchEqual(P); TzGo(P); TzEliminate(P); od;
Hp := FpGroupPresentation(P);;
AppendTo(out, "aggressive Tietze: ", Length(GeneratorsOfGroup(Hp)), " gens, ", Length(RelatorsOfFpGroup(Hp)), " rels, total length ", Sum(List(RelatorsOfFpGroup(Hp), Length)), "\n");
if Length(GeneratorsOfGroup(Hp)) = 1 then AppendTo(out, "=> G cyclic\n"); else AppendTo(out, "rels: ", RelatorsOfFpGroup(Hp), "\n"); fi;
AppendTo(out, "done\n");
