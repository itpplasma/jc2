Print("abelian invariants: ", AbelianInvariants(G), "\n");
S := SimplifiedFpGroup(G);;
Print("simplified: ", Length(GeneratorsOfGroup(S)), " gens, ", Length(RelatorsOfFpGroup(S)), " rels\n");
if Length(GeneratorsOfGroup(S)) > 1 then
  Print("index of <s1> in simplified (Todd-Coxeter): ", Index(S, Subgroup(S, [S.1])), "\n");
fi;
QUIT;
