# pres.g: print the simplified presentation of G and its abelian invariants.
ShowPres := function()
  local H;
  H := SimplifiedFpGroup(G);
  Print("gens ", Length(GeneratorsOfGroup(H)), " rels ", Length(RelatorsOfFpGroup(H)), " ", RelatorsOfFpGroup(H), "\n");
  Print("abelian invariants ", AbelianInvariants(G), "\n");
end;;
